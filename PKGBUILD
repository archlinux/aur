# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor: PolpOnline <aur at t0mmy dot anonaddy dot com>
pkgname=gitify
_pkgname=Gitify
pkgver=8.4.0
_electronversion=45
_nodeversion=26
pkgrel=1
pkgdesc="GitHub notifications on your menu bar."
arch=('any')
url='https://www.gitify.io/'
_ghurl="https://github.com/gitify-app/gitify"
license=('MIT')
depends=(
    "electron${_electronversion}"
)
makedepends=(
    'gendesk'
    'nvm'
    'npm'
    'pnpm'
    'git'
    'jq'
)
source=(
    "${pkgname}-${pkgver}.tar.gz::${_ghurl}/archive/refs/tags/v${pkgver}.tar.gz"
    "${pkgname}.js"
    "${pkgname}.sh"
)
sha256sums=('c8439d0cdb8b748391c0f69e91e28d8be09a44cea265ccdc0e55fb96b8f6ccee'
            'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${pkgname}-${pkgver}"
}
_ensure_local_nvm() {
	local NVM_DIR="${srcdir}/.nvm"
	source /usr/share/nvm/init-nvm.sh || [[ $? != 1 ]]
	nvm install "${_nodeversion}"
	nvm use "${_nodeversion}"
}
_get_app_dir() {
	find "${srcdir}" -type f -name resources.pak ! -path '*/node_modules/*' \
		-exec sh -c '[ -d "${1%/*}/resources" ] && printf "%s\n" "${1%/*}"' _ {} \; -quit 2>/dev/null
}
_get_electron_version() {
	_electronversion="$(grep -oE 'electron:[[:space:]]*[^:[:space:]]+[[:space:]]*[0-9]+' "$(_get_project_dir)/pnpm-workspace.yaml" | head -1 | grep -oE '[0-9]+' | head -1)"
	[[ "$_electronversion" =~ ^[0-9] ]] || { echo -e "ERROR: cannot detect Electron major version" >&2; return 1; }
	echo -e "Electron version: \033[1;32m${_electronversion}\033[0m"
}
_delete_other_arch_files() {
	_arch_regex='darwin|macos|osx|android|bsd|musl|loong|riscv|win32|win64|ia32'; _target_dir="${_app_dir}/resources"
	[[ ${CARCH:-} == aarch64 ]] && _arch_regex+='|x64|amd64|x86_64' || _arch_regex+='|arm64|aarch64|armv[67]l?'
	_regex_full=".*/([^/]*[^[:alnum:]])?(${_arch_regex})([^[:alnum:]].*)?$"
	find "${_target_dir}" -mindepth 1 -regextype posix-extended \
		\( -ipath '*/assets/*' -o -ipath '*/icons/*' -o -ipath '*/locales/*' -o -ipath '*.appiconset*' -o -ipath '*.iconset*' \) -prune -o \
		\( \( -type d -o \( -type f \( -name '*.node' -o -name '*.so*' -o -name '*.dll' -o -name '*.dylib' -o -name '*.exe' -o -name '*.lib' \) \) \) -iregex "${_regex_full}" \
		-o \( -type f -iregex '.*/(app-update\.yml|default_app\.asar|package-type|apparmor-profile)$' \) \) -prune -exec rm -rf -- {} +
}
_set_electron_build_env() {
	export ELECTRON_DIST="/usr/lib/electron${_electronversion}"
	export ELECTRON_OVERRIDE_DIST_PATH="${ELECTRON_DIST}"
	export ELECTRON_SKIP_BINARY_DOWNLOAD=1
	export ELECTRON_BUILDER_OFFLINE=true
	export SYSTEM_ELECTRON_VERSION="$(electron${_electronversion} -v | sed 's/^v//')"
}
_set_build_cache() {
	export HOME="${srcdir}/.home"
	export XDG_CACHE_HOME="${HOME}/.cache"
	export XDG_CONFIG_HOME="${HOME}/.config"
	export XDG_DATA_HOME="${HOME}/.local/share"
	export XDG_STATE_HOME="${HOME}/.local/state"
	mkdir -p "${HOME}" "${XDG_CACHE_HOME}" "${XDG_CONFIG_HOME}" "${XDG_DATA_HOME}" "${XDG_STATE_HOME}"
}
_set_pnpm_build_env() {
	_set_build_cache
	export PNPM_HOME="${HOME}/.pnpm/bin" pnpm_config_store_dir="${HOME}/.pnpm_store" pnpm_config_global_dir="${HOME}/.pnpm/global" pnpm_config_node_linker=hoisted COREPACK_HOME="${HOME}/.corepack" npm_config_cache="${HOME}/.npm_cache"
	export COREPACK_NPM_REGISTRY="${COREPACK_NPM_REGISTRY:-${NPM_CONFIG_REGISTRY:-https://registry.npmjs.org}}" npm_config_registry="${COREPACK_NPM_REGISTRY}"
	mkdir -p "${PNPM_HOME}" "${pnpm_config_store_dir}" "${pnpm_config_global_dir}" "${COREPACK_HOME}" "${npm_config_cache}"
	export PATH="${PNPM_HOME}:${PATH}"
	_pkgjson="$(_get_project_dir)/package.json"
	_ver="${_pnpmver:-$(awk '/"packageManager"[[:space:]]*:[[:space:]]*\{/{pm=1; next} /"packageManager"[[:space:]]*:[[:space:]]*"/{pm=1} pm && /"version"/{gsub(/[^0-9.]/,""); print; exit}' "${_pkgjson}" 2>/dev/null)}"
	[[ -n "${_ver}" ]] || _ver="$(grep -oE '"pnpm"[[:space:]]*:[[:space:]]*"[^"]+"' "${_pkgjson}" 2>/dev/null | head -n1 | grep -oE '[0-9][0-9.]*')"
	[[ -n "${_ver}" ]] && npm install -g "pnpm@${_ver}" --prefix "${HOME}/.pnpm" --registry "${COREPACK_NPM_REGISTRY}"
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_project_dir)/assets/images/app-icon.ico"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	[[ "${_src}" == *.svg ]] && install -Dm644 "${_src}" "${_dir}/scalable/apps/${pkgname%-bin}.svg"
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname}.png"
	done
}
prepare() {
    cd "$(_get_project_dir)"
    _get_electron_version
    sed -i -e "
        s/@electronversion@/${_electronversion}/g
        s/@appname@/${pkgname}/g
    " "${srcdir}/${pkgname}.sh"
    gendesk -f -n -q \
        --pkgname="${pkgname}" \
        --pkgdesc="${pkgdesc}" \
        --categories="Development" \
        --name="${_pkgname}" \
        --exec="${pkgname} --password-store=gnome-keyring %U"
    _ensure_local_nvm
    _set_electron_build_env
    _set_pnpm_build_env
    jq --arg ver "${SYSTEM_ELECTRON_VERSION}" '.devDependencies.electron = $ver' package.json > package.json.tmp && mv package.json.tmp package.json
    export NODE_ENV=development
    pnpm install
}
build() {
    cd "$(_get_project_dir)"
    _ensure_local_nvm
    _set_electron_build_env
    _set_pnpm_build_env
    export NODE_ENV=production
    pnpm run build
    pnpm -c exec "electron-builder --linux dir -c.electronDist=${ELECTRON_DIST} --config electron-builder.js"
    _app_dir="$(_get_app_dir)"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
    install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 "${srcdir}/${pkgname}.js" -t "${pkgdir}/usr/lib/${pkgname}"
    cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname}/"
    install -Dm644 "$(_get_project_dir)/${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
    _generate_icons
    install -Dm644 "$(_get_project_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}