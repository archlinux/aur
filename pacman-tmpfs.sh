#!/usr/bin/env bash
set -euo pipefail
# v40
#    added func have
# v39
#    /etc/{makepkg.conf,pacman.conf} используется без измений кроме Color, VerbosePkgLists
#    новая логика:
#    если есть в  аргументах --default то
#       main: удаляем слово --default из аргументов
#       _run_packer: получаем sudo method удаляем ссылки /usr/local/bin/<links to pacman-tmpfs.sh>
#       _run_packer: выполняем тупа ${PACKER_BIN} ${SCRIPT_ARGS} без всяких изменеий
#       _cleanup   : восстанавливаем ссылки

#   если обычный запуск
#     внутри pacman yay paru есть перевызовы которые за счет /usr/local/bin/<links to pacman-tmpfs.sh>
#     перевызывают сам pacman-tmpfs.sh и идет создание временных папок

TMP_PACKER_DIR='/tmp/.packer_wrapper_tmp'
TMP_PACKER_DIR=${ mktemp --dry-run ${TMP_PACKER_DIR}_${EUID}_XXXXXXXXXX; }
TMP_PACMAN_CACHE_DIR=${TMP_PACKER_DIR}/pacman_cache/
TMP_PACMAN_CONF_PATH=${TMP_PACKER_DIR}/pacman_tmp.conf
TMP_PACMAN_LOG_PATH=${TMP_PACKER_DIR}/pacman_tmp.log
TMP_MAKEPKG_CONF_PATH=${TMP_PACKER_DIR}/makepkg_tmp.conf

SUPPORTED_PACKAGERS_ARR=( pacman yay paru )

# параметры запуска pacman (по умолчанию tmpfs)
PACMAN_CMD_OPTIONS_ARRAY=(
    "--config   ${TMP_PACMAN_CONF_PATH}"
    "--cachedir ${TMP_PACMAN_CACHE_DIR}"
    "--logfile  ${TMP_PACMAN_LOG_PATH}"
    '--color always'
)

# добавляемые опции во временный pacman.conf.
# ПЕРЕРАБОТАТЬ: Как быть если составной параметр типа: ParallelDownloads = 5 ????
# прям здесь сделать комманду sed для замены ?
PACMAN_CONF_OPTIONS_ARRAY=(
    'Color'
    'VerbosePkgLists'
)

MAKEPKG_CONF_OPTIONS='
#MAKEFLAGS="-j$(nproc)"
# disable creating debug packages
#OPTIONS+=(!debug)
# disable compression entirely. see: man makepkg.conf
PKGEXT=".pkg.tar"
SRCEXT=".src.tar"
'

# associated array of env folders to create
declare -rA ENV_FOLDERS_ARRAY=(
    # to disable pacman warning: no ... cache exists, creating...
        [TMP_PACKER_DIR]=${TMP_PACKER_DIR}
  [TMP_PACMAN_CACHE_DIR]=${TMP_PACMAN_CACHE_DIR}
    # env vars for yay ( see: man yay )
               [AURDEST]=${TMP_PACKER_DIR}/packer/_AURDEST
       [XDG_CONFIG_HOME]=${TMP_PACKER_DIR}/packer/_XDG_CONFIG_HOME
        [XDG_CACHE_HOME]=${TMP_PACKER_DIR}/packer/_XDG_CACHE_HOME
               [GOCACHE]=${TMP_PACKER_DIR}/packer/_GOCACHE
    # env vars for paru ( see: man paru )
        [XDG_STATE_HOME]=${TMP_PACKER_DIR}/packer/_XDG_STATE_HOME
    # env vars for makepkg ( see: man makepkg.conf; /etc/makepkg.conf )
              [BUILDDIR]=${TMP_PACKER_DIR}/makepkg/_BUILDDIR
               [PKGDEST]=${TMP_PACKER_DIR}/makepkg/_PKGDEST
               [SRCDEST]=${TMP_PACKER_DIR}/makepkg/_SRCDEST
            [SRCPKGDEST]=${TMP_PACKER_DIR}/makepkg/_SRCPKGDEST
               [LOGDEST]=${TMP_PACKER_DIR}/makepkg/_LOGDEST
)

DEFAULT_OPTION_STR='--default'

SCRIPT_ARGS=${*}
CALLABLE_PACKER=${ basename ${0}; }

#-------------------------------------------------------------------------------
function __main__ ()
{
    # ищем слово опции умолчаний в аргументах. contains in array: https://stackoverflow.com/a/28032613
    DEFAULT_FLAG=0
    if grep --quiet --word-regexp -- ${DEFAULT_OPTION_STR} <<< "${SCRIPT_ARGS}"; then
        DEFAULT_FLAG=1
        SCRIPT_ARGS=${SCRIPT_ARGS//${DEFAULT_OPTION_STR}/} # удаляем слово заменой умолчаний из параметров. from: https://github.com/koalaman/shellcheck/wiki/SC2001
    fi

    local _pacman_cache_location=${ (( DEFAULT_FLAG == 0 )) && echo tmpfs || echo CacheDir: ${ pacman-conf CacheDir; }; }
    say ":: wrapper ${CALLABLE_PACKER} ${_pacman_cache_location}"

    if [[ ${SCRIPT_ARGS} == *'-Sc'* ]]; then # просто очищаем локальные кеши
        _get_available_sudo_method
        _clear_all_local_caches
        exit 0;
    fi

    _check_packer_exist
    trap _cleanup EXIT                       # регистрируем обработчик сигнала EXIT типа Ctrl+C, список: trap -l
    _prepare_folders_and_configs
    _run_packer
}

#-------------------------------------------------------------------------------
function _cleanup ()
{
    if (( DEFAULT_FLAG == 1 )); then
        _restore_packagers_links
        return 0;
    fi

    say ':: cleaning'
    # pacman yay
    rm -rf /var/cache/pacman/pkg/* "${ pacman-conf CacheDir; }*"  \
                               > /dev/null 2>&1 || true
    rm -rf ${TMP_PACKER_DIR}   > /dev/null 2>&1 || true
    # yay defaults
    rm -rf ~/.cache/yay        > /dev/null 2>&1 || true
    rm -rf ~/.config/yay       > /dev/null 2>&1 || true
    # paru defaults
    rm -rf ~/.cache/paru       > /dev/null 2>&1 || true
    rm -rf ~/.local/state/paru > /dev/null 2>&1 || true
}

#-------------------------------------------------------------------------------
function _clear_all_local_caches ()
{
    say ':: cleaning local caches:'

    local -a caches_path_arr=(
        ${ pacman-conf CacheDir; }*
        ${ pacman-conf DBPath;   }db.lck
        ${ pacman-conf LogFile;  }
    )

    # get users homes from https://www.cyberciti.biz/faq/linux-list-users-command/
    local _l="/etc/login.defs"
    local _p="/etc/passwd"

    ## get mini UID limit ##
    local l=$(grep "^UID_MIN" $_l)

    ## get max UID limit ##
    local l1=$(grep "^UID_MAX" $_l)

    ## use awk to print if UID >= $MIN and UID <= $MAX and shell is not /sbin/nologin   ##
    local users_homes_str=${ awk -F':' -v "min=${l##UID_MIN}" -v "max=${l1##UID_MAX}" '{ if ( $3 >= min && $3 <= max  && $7 != "/sbin/nologin" ) print $6 }' "$_p"; }
    users_homes_str+=$(echo -e '\n/root');
    local h
    for h in ${users_homes_str}; do
        caches_path_arr+=(
                # yay defaults
                ${h}/.cache/yay/
                ${h}/.config/yay/
                # paru defaults
                ${h}/.cache/paru/
                ${h}/.local/state/paru/
        )
    done
    # очистка
    for h in ${caches_path_arr[@]}; do
        ${SUDO_METHOD} rm -rf ${h} > /dev/null 2>&1 || true
        echo ${h}
    done
    say ':: cleaning done.'
}

#-------------------------------------------------------------------------------
function _remove_packagers_links ()
{
    local p
    for p in ${SUPPORTED_PACKAGERS_ARR[@]}; do
        ${SUDO_METHOD} rm -f /usr/local/bin/${p}
    done
}

#-------------------------------------------------------------------------------
function _restore_packagers_links ()
{
    local p
    for p in ${SUPPORTED_PACKAGERS_ARR[@]}; do
        ${SUDO_METHOD} ln -sf /usr/lib/pacman-tmpfs/pacman-tmpfs.sh /usr/local/bin/${p}
    done
}

#-------------------------------------------------------------------------------
function _check_packer_exist ()
{
    PACKER_BIN="/usr/bin/${CALLABLE_PACKER}"
    if ! have ${PACKER_BIN}; then
        warning ":: error: ${CALLABLE_PACKER}: packer command: /usr/bin/${CALLABLE_PACKER} not found. Not installed ? ... exit"
        exit 1
    fi
}

#-------------------------------------------------------------------------------
function _get_available_sudo_method ()
{
    have sudo && { SUDO_METHOD='sudo'; return 0; }
    have doas && { SUDO_METHOD='doas'; return 0; }
    SUDO_METHOD='run0'
}

#-------------------------------------------------------------------------------
function _prepare_folders_and_configs ()
{
    # баг в pacman когда не удаляются папки c предыдущих разов работы yay /var/cache/pacman/pkg/download-JUwrO8
    rm -rf /var/cache/pacman/pkg/* "${ pacman-conf CacheDir; }*" > /dev/null 2>&1 || true

    (( DEFAULT_FLAG == 1 )) && return 0;

    # строка всех папок. ENV_FOLDERS_ARRAY merge values
    local _env_folders_str=${ENV_FOLDERS_ARRAY[*]}
    # get string of folders  merged key=val (environment variables). восклицательный знак перед переменной - ключ
    for key in "${!ENV_FOLDERS_ARRAY[@]}"; do
        ENV_FOLDERS_KEY_VALUE_STR+="$key=${ENV_FOLDERS_ARRAY[$key]} ";
    done

    mkdir -p ${_env_folders_str} # создаётся каждый раз при перевызовах со своими правами

    # генерим временный makepkg.conf
    cp -f /etc/makepkg.conf ${TMP_MAKEPKG_CONF_PATH}
    echo "${MAKEPKG_CONF_OPTIONS}" | tee -a ${TMP_MAKEPKG_CONF_PATH} > /dev/null

    # генерим временный pacman.conf с подстановкой своих значений
    local _pacman_option
    cp -f /etc/pacman.conf ${TMP_PACMAN_CONF_PATH}
    for _pacman_option in ${PACMAN_CONF_OPTIONS_ARRAY[*]}; do
        # удаляем по паттерну и сразу добавляем после [options]
        sed -i "/${_pacman_option}/d; /\[options\]/a ${_pacman_option}" ${TMP_PACMAN_CONF_PATH}
    done
}

#-------------------------------------------------------------------------------
function _run_packer ()
{
    local _aur_helper_addon='--pacman /usr/bin/pacman'           # for yay pacman direct call to avoid recall from /usr/local/bin
    [[ ${CALLABLE_PACKER} == 'pacman' ]] && _aur_helper_addon='' # для pacman не нужно указывать (выдаст ошибку)

    if (( DEFAULT_FLAG == 1 )); then
        _get_available_sudo_method
        _remove_packagers_links
        sync
        ${PACKER_BIN} ${SCRIPT_ARGS}
        # _restore_packagers_links <- в _cleanup
    else
        env MAKEPKG_CONF=${TMP_MAKEPKG_CONF_PATH} ${ENV_FOLDERS_KEY_VALUE_STR} ${PACKER_BIN} ${_aur_helper_addon} ${PACMAN_CMD_OPTIONS_ARRAY[*]} ${SCRIPT_ARGS}
    fi
}

#-------------------------------------------------------------------------------
# если вывод не в stdout то ничего не пишем, типа потом можно обработать
function say    () { ! [[ -t 1 ]] && return 0; colorCode='0;36'; printf "\033[${colorCode}m%s\n\033[0m" "$*"; }
#-------------------------------------------------------------------------------
function warning() { ! [[ -t 1 ]] && return 0; colorCode='0;91'; printf "\033[${colorCode}m%s\n\033[0m" "$*"; }
#-------------------------------------------------------------------------------
function have() { command -v "${1}" >/dev/null 2>&1; }
#-------------------------------------------------------------------------------
__main__ "${@}"
