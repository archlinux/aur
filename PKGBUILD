# Maintainer: Vincent Schult <viboschu@gmail.com>

pkgname=statanow
pkgver=19.5.20261209
pkgrel=1
pkgdesc="Continuous-release statistical software for data science."
arch=('x86_64')
url='https://www.stata.com/statanow'
license=('LicenseRef-Stata-EULA')
depends=(
    'alsa-lib'
    'at-spi2-core'
    'awk'
    'bash'
    'cairo'
    'curl'
    'fontconfig'
    'freetype2'
    'gdk-pixbuf2'
    'glib2'
    'glibc'
    'gtk2'
    'hicolor-icon-theme'
    'libgcc'
    'libstdc++'
    'libx11'
    'libxext'
    'libxi'
    'libxrender'
    'libxtst'
    'ncurses'
    'pango'
    'zlib'
)
makedepends=('patchelf')
optdepends=(
    'evince: default viewer for Stata PDF documentation'
    'firefox: default browser for opening web links'
    'ipython: PyStata magic commands'
    'python: PyStata and Python integration'
    'python-numpy: array exchange with PyStata'
    'python-pandas: DataFrame exchange with PyStata'
)
provides=("stata=${pkgver%.*}")
conflicts=('stata')
options=('!strip' '!debug')
install="${pkgname}.install"

_majorver="${pkgver%%.*}"
# tested base revisions: ado:docs:utils
_tested_base_revisions=('20260812:20260812:20260812')
_exe_revision=20261209
_ado_revision=20261209
_docs_revision=20261104
_util_revision=20261209
_installer="StataNow${_majorver}Linux64.tar.gz"
_update="statanow${_majorver}update_linux64"

# Request full byte range because ordinary GET responses from update server may omit Content-Length
# and terminate prematurely, resulting in truncated downloads.
DLAGENTS=(
    'https::/usr/bin/curl -qgb "" -fL --range 0- --retry 3 --retry-delay 3 -o %o %u'
    "${DLAGENTS[@]}"
)

# Obtain the installer directly from StataCorp.
source=(
    "${_installer}::local://${_installer}"
    "${_update}-${pkgver}.tar::https://www.stata.com/support/updates/statanow${_majorver}/${_update}.tar"
    'statanow-be.desktop'
    'statanow-se.desktop'
    'statanow-mp.desktop'
)

noextract=("${_update}-${pkgver}.tar")

# Skip checksum verification for installer, as different upstream revisions may have same filename
sha256sums=(
    'SKIP'
    'd9ca34de5aaeb203d620f220a006148b14e40ef0f0d9d2cee6106b9962b370b6'
    '502bbf397ef3c780dc6969623f6f3cbd12f7b2d7a92b7a2772c2ae5992b33958'
    '163f6d0989a34eb111a4327c85a4ea33a733d6d6d9b172d30150a7c2d25fa09a'
    'a457f751127daa479776494444c135ca7815660784bda84f0aea639b759d142a'
)

_read_revision(){
    local file="$1"
    local raw

    if [[ ! -f "$file" ]]; then
        printf 'Missing revision marker: %s\n' "$file" >&2
        return 1
    fi

    raw="$(cat -- "$file")" || return 1

    if [[ ! "$raw" =~ ^[0-9]{1,2}[[:blank:]]+[[:alpha:]]{3}[[:blank:]]+[0-9]{4}$ ]]; then
        printf 'Invalid revision marker: %s\n' "$file" >&2
        return 1
    fi

    LC_ALL=C date -d "$raw" +%Y%m%d
}

_check_revision(){
    local file="$1"
    local expected="$2"
    local actual

    actual="$(_read_revision "$file")"

    if [[ "$actual" != "$expected" ]]; then
        printf 'Unexpected revision in %s: %s (expected %s)\n' "$file" "$actual" "$expected" >&2
        return 1
    fi
}

_apply_update()(
    local -x LC_ALL=C
    local _instdir="$1"
    local _updatedir="$2"
    local _base_docs_revision="$3"
    local _stage="${srcdir}/${pkgname}-ado-update"
    local _adobase="${_instdir}/ado/base"
    local archive component revision
    local day month year name subdir f
    local -a archives

    # Update executables
    printf 'Updating Stata executables\n'

    for archive in linux.64/stata.zip linux.64-se/stata-se.zip linux.64-mp/stata-mp.zip; do
        bsdtar --no-same-owner --no-same-permissions -xf "${_updatedir}/${archive}" -C "$_instdir"
    done

    # Replace utils
    printf 'Updating Stata utilities\n'

    for component in java jar pystata; do
        rm -rf -- "${_instdir}/utilities/${component}"

        bsdtar --no-same-owner --no-same-permissions \
            -xf "${_updatedir}/utilities/linux.64/${component}.zip" -C "${_instdir}/utilities"
    done

    install -pm644 "${_updatedir}/utilities/linux.64/update" "${_instdir}/utilities/update"

    # Update documentation according to upstream manifest
    printf 'Updating Stata documentation\n'

    while read -r day month year name || [[ -n "$day" ]]; do
        [[ -n "$day" ]] || continue

        revision="$(date -d "$day $month $year" +%Y%m%d)"

        if [[ "$revision" > "$_base_docs_revision" ]]; then
            if [[ "$name" != *.pdf || "$name" == */* ]]; then
                printf 'Unexpected documentation filename: %s\n' "$name" >&2
                return 1
            fi

            bsdtar --no-same-owner --no-same-permissions -xf "${_updatedir}/docs/${name}.zip" \
                -C "${_instdir}/docs"
        fi
    done < "${_updatedir}/docs/contents"

    install -pm644 "${_updatedir}/docs/update" "${_instdir}/docs/update"

    # Apply cumulative ado updates
    printf 'Updating Stata ado-files\n'

    rm -rf -- "$_stage"
    install -dm755 "$_stage"

    shopt -s nullglob dotglob

    archives=("$_updatedir"/ado/ado_*.zip)

    if [[ "${#archives[@]}" -ne 1 ]]; then
        printf 'Expected exactly one ado update archive\n' >&2
        return 1
    fi

    bsdtar --no-same-owner --no-same-permissions -xf "${archives[0]}" -C "$_stage"

    install -dm755 "$_adobase"/{_,{0..9},{a..z},jar,py,resource,style}

    for f in "$_stage"/*; do
        if [[ ! -f "$f" || -L "$f" ]]; then
            printf 'Unexpected ado archive entry: %s\n' "$f" >&2
            return 1
        fi

        name="${f##*/}"

        case "$name" in
            contents|update)
                continue
                ;;
            *.jar)
                subdir=jar
                ;;
            *.py)
                subdir=py
                ;;
            *.resource)
                subdir=resource
                ;;
            *.style)
                subdir=style
                ;;
            *)
                subdir="${name:0:1}"
                subdir="${subdir,,}"

                if [[ ! "$subdir" =~ ^[a-z0-9_]$ ]]; then
                    printf 'Unexpected ado filename: %s\n' "$name" >&2
                    return 1
                fi
                ;;
        esac

        install -pm644 "$f" "${_adobase}/${subdir}/${name}"
    done

    install -pm644 "${_updatedir}/ado/update" "${_adobase}/update"

    rm -rf -- "$_stage"
)

prepare(){
    local _srcinstdir="${srcdir}/${pkgname}"
    local _updatedir="${srcdir}/stata${_majorver}update_linux64"
    local _release="${pkgver%.*}"
    local _base_ado _base_docs _base_utilities
    local _base_revisions _tested
    local _base_tested=false
    local archive f

    # Extract base installer
    rm -rf "$_srcinstdir"
    install -dm755 "$_srcinstdir"

    for archive in ado base bins docs; do
        bsdtar --no-same-owner --no-same-permissions -xf "${srcdir}/unix/linux64/${archive}.taz" \
            -C "$_srcinstdir"
    done

    # Validate base installer
    if [[ ! -f "${_srcinstdir}/isstata.${_release//./}" ]]; then
        printf 'Unexpected Stata release series\n' >&2
        return 1
    fi

    if [[ -e "${_srcinstdir}/stata.lic" || -L "${_srcinstdir}/stata.lic" ]]; then
        printf 'Unexpected license file in source tree\n' >&2
        return 1
    fi

    _base_ado="$(_read_revision "${_srcinstdir}/ado/base/update")"
    _base_docs="$(_read_revision "${_srcinstdir}/docs/update")"
    _base_utilities="$(_read_revision "${_srcinstdir}/utilities/update")"

    printf 'Base installer revisions: %s:%s:%s\n' "$_base_ado" "$_base_docs" "$_base_utilities"

    # Avoid accidentally downgrading if installer is newer
    if [[ "$_base_ado" > "$_ado_revision" ||
        "$_base_docs" > "$_docs_revision" ||
        "$_base_utilities" > "$_util_revision" ]]; then
        printf 'Base installer has components newer than this package.\n' >&2
        printf 'Refusing to downgrade the installed components.\n' >&2
        printf 'Please check if newer PKGBUILD is available or flag out-of-date.\n' >&2
        return 1
    fi

    # Warn if base is untested
    _base_revisions="${_base_ado}:${_base_docs}:${_base_utilities}"

    for _tested in "${_tested_base_revisions[@]}"; do
        if [[ "$_base_revisions" == "$_tested" ]]; then
            _base_tested=true
            break
        fi
    done

    if [[ "$_base_tested" == false ]]; then
        printf 'Warning: untested base installer revision\n' >&2
        printf 'Base revision identifier: %s\n' "$_base_revisions" >&2
        printf 'Please report this identifier and whether the installation succeeded.\n' >&2
        printf 'In case of failure, include relevant logs with personal and licensing info removed.\n' >&2
    fi

    # Extract update archive
    rm -rf -- "$_updatedir"

    bsdtar --no-same-owner --no-same-permissions -xf "${srcdir}/${_update}-${pkgver}.tar" \
        -C "$srcdir"

    # Validate update metadata
    for f in linux.64/update linux.64-se/update linux.64-mp/update; do
        _check_revision "${_updatedir}/${f}" "$_exe_revision"
    done

    _check_revision "${_updatedir}/ado/update" "$_ado_revision"
    _check_revision "${_updatedir}/docs/update" "$_docs_revision"
    _check_revision "${_updatedir}/utilities/linux.64/update" "$_util_revision"

    # Apply update
    _apply_update "$_srcinstdir" "$_updatedir" "$_base_docs"

    # Validate resulting installation
    _check_revision "${_srcinstdir}/ado/base/update" "$_ado_revision"
    _check_revision "${_srcinstdir}/utilities/update" "$_util_revision"
    _check_revision "${_srcinstdir}/docs/update" "$_docs_revision"

    # Arch only provides wide-character ncurses, but the non-wide dependency is unused.
    # Remove the unused libncurses.so.6 dependency for compatibility.
    # This modification was explicitly authorized by Stata Technical Support
    # via email dated 2026-12-10.
    # StataCorp intends to resolve this issue in a future upstream update,
    # making this patch unnecessary once it's available.
    cd "$_srcinstdir"

    for f in stata stata-se stata-mp libstata.so libstata-se.so libstata-mp.so; do
        patchelf --remove-needed libncurses.so.6 "$f"
    done
}

package(){
    local _instdir="${pkgdir}/opt/${pkgname}"
    local f

    install -dm755 "$_instdir"

    cp -a --no-preserve=ownership "${srcdir}/${pkgname}/." "$_instdir/"

    cd "$_instdir"

    # Installation directory
    chmod 755 .

    # License init and helper executables
    chmod 755 stinit stata_br stata_pdf

    # Stata executables
    for f in "st${_majorver}" stata xstata stata-se xstata-se stata-mp xstata-mp; do
        if [[ -f "$f" ]]; then
            chmod 755 "$f"
        fi
    done

    # Shared libs and app data
    for f in libstata.so libstata-se.so libstata-mp.so isstata.* auto.dta \
        "stata${_majorver}.png"; do
        if [[ -f "$f" ]]; then
            chmod 644 "$f"
        fi
    done

    # Docs
    chmod 755 docs

    for f in docs/*.pdf docs/update; do
        if [[ -f "$f" ]]; then
            chmod 644 "$f"
        fi
    done

    # Utils
    if [[ -d utilities ]]; then
        find utilities -type d -exec chmod 755 {} +
        find utilities -type f -perm -100 -exec chmod 755 {} +
        find utilities -type f ! -perm -100 -exec chmod 644 {} +
    fi

    # ado files
    find ado -type d -exec chmod 755 {} +
    find ado -type f -exec chmod 644 {} +

    # Upstream license
    install -Dm644 "${srcdir}/license.pdf" "${pkgdir}/usr/share/licenses/${pkgname}/license.pdf"

    # CLI and graphical executables
    install -dm755 "${pkgdir}/usr/bin"

    for f in stata xstata stata-se xstata-se stata-mp xstata-mp; do
        if [[ -f "${_instdir}/${f}" ]]; then
            ln -s "/opt/${pkgname}/${f}" "${pkgdir}/usr/bin/${f}"
        fi
    done

    # Install app icon
    install -Dm644 "${_instdir}/stata${_majorver}.png" \
        "${pkgdir}/usr/share/icons/hicolor/128x128/apps/${pkgname}.png"

    # Desktop integration
    install -dm755 "${pkgdir}/usr/share/applications"

    install -m644 "${srcdir}"/statanow-{be,se,mp}.desktop "${pkgdir}/usr/share/applications/"
}
