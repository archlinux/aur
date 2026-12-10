# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=bdash-git
_pkgname=Bdash
pkgver=1.36.0.r2.g5678518
_electronversion=42
_nodeversion=24
pkgrel=1
pkgdesc="Simple SQL Client for lightweight data analysis."
arch=('x86_64')
url="https://bdash-app.github.io/"
_ghurl="https://github.com/bdash-app/bdash"
license=('MIT')
conflicts=("${pkgname%-git}")
provides=("${pkgname%-git}=${pkgver%.r*}")
depends=(
	"electron${_electronversion}"
)
makedepends=(
	'npm'
	'yarn'
	'git'
	'nvm'
	'gendesk'
	'python'
	'jq'
)
source=(
	"${pkgname//-/.}::git+${_ghurl}.git"
	"${pkgname%-git}.js"
	"${pkgname%-git}.sh"
)
sha256sums=('SKIP'
			'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
			'739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
_get_project_dir() {
	local _n=${source[0]%%::*}
	[[ ${_n} == "${source[0]}" ]] && { _n=${_n##*/}; _n=${_n%.git}; }
	_n=${_n%.tar.gz}; _n=${_n%.tgz}; _n=${_n%.tar.xz}; _n=${_n%.zip}
	printf '%s\n' "${srcdir}/${_n}"
}
pkgver() {
	cd "$(_get_project_dir)" || return 1
	local _t _n _s
	_t=$(git tag | grep -iE '^v?[0-9]+(\.[0-9]+)+$' | sort -rVf | head -n1)
	_n=$(git rev-list --count "${_t:+$_t..}HEAD")
	_s=$(git rev-parse --short=7 HEAD)
	[[ -n $_t ]] && printf '%s.r%s.g%s\n' "${_t#[vV]}" "$_n" "$_s" || printf 'r%s.%s\n' "$_n" "$_s"
}
_ensure_local_nvm() {
	local NVM_DIR="${srcdir}/.nvm"
	source /usr/share/nvm/init-nvm.sh || [[ $? != 1 ]]
	nvm install "${_nodeversion}"
	nvm use "${_nodeversion}"
}
_get_app_dir() {
	find "${srcdir}" -type f -name "resources.pak" ! -path "*/node_modules/*" -printf '%h\n' 2>/dev/null \
		| while read -r d; do [[ -d "${d}/resources" ]] && { echo "$d"; return 0; }; done
}
_get_electron_version() {
	local _v=$(find "$(_get_project_dir)" -name package.json ! -path '*/node_modules/*' -exec jq -r '.. | (.electron? // empty) | strings' {} + 2>/dev/null | sed 's/^[^0-9]*//' | grep -E '^[0-9]' | head -1 | sed 's/\..*//')
	_v=${_v:-$(grep -hoE 'electron[@":][^0-9]*[0-9]+\.[0-9.]+' "$(_get_project_dir)"/*lock* 2>/dev/null | grep -oE '[0-9]+\.[0-9.]+' | head -1 | sed 's/\..*//')}
	[[ "$_v" =~ ^[0-9] ]] || return 1
	(( ${_v} == _electronversion )) && echo -e "\033[1;32mElectron version: ${_v}\033[0m" || echo -e "\033[1;31mElectron version: ${_v} (expected ${_electronversion})\033[0m"
}
_delete_other_arch_files() {
	local a r='darwin|macos|osx|android|bsd|musl|loong|riscv|win32|win64|ia32' x; a="$(_get_app_dir)"
	[[ -d $a/resources ]] && a+=/resources
	[[ ${CARCH:-} == aarch64 ]] && r+='|x64|amd64|x86_64' || r+='|arm64|aarch64|armv[67]l?'
	x=".*/([^/]*[^[:alnum:]])?($r)([^[:alnum:]].*)?$"
	find "$a" -mindepth 1 -regextype posix-extended \
		\( -ipath '*/assets/*' -o -ipath '*/icons/*' -o -ipath '*/locales/*' -o -ipath '*.appiconset*' -o -ipath '*.iconset*' \) -prune -o \
		\( \( -type d -o \( -type f \( -name '*.node' -o -name '*.so*' -o -name '*.dll' -o -name '*.dylib' -o -name '*.exe' -o -name '*.lib' \) \) \) -iregex "$x" \
		-o \( -type f -iregex '.*/resources/(app-update\.yml|default_app\.asar|package-type|apparmor-profile)$' \) \) -prune -exec rm -rf -- {} +
}
_set_electron_build_env() {
	export ELECTRON_DIST="/usr/lib/electron${_electronversion}"
	export ELECTRON_OVERRIDE_DIST_PATH="${ELECTRON_DIST}"
	export ELECTRON_SKIP_BINARY_DOWNLOAD=1
	export ELECTRON_BUILDER_OFFLINE=true
	export SYSTEM_ELECTRON_VERSION="$(<"${ELECTRON_DIST}/version")"
}
_set_build_cache() {
	export HOME="${srcdir}/.home"
	export XDG_CACHE_HOME="${HOME}/.cache"
	export XDG_CONFIG_HOME="${HOME}/.config"
	export XDG_DATA_HOME="${HOME}/.local/share"
	export XDG_STATE_HOME="${HOME}/.local/state"
	mkdir -p "${HOME}" "${XDG_CACHE_HOME}" "${XDG_CONFIG_HOME}" "${XDG_DATA_HOME}" "${XDG_STATE_HOME}"
}
_set_yarn_build_env() {
	_set_build_cache
	export YARN_CACHE_FOLDER="${HOME}/.yarn/cache" YARN_NETWORK_CONCURRENCY=32 \
		COREPACK_HOME="${HOME}/.corepack" npm_config_cache="${HOME}/.npm_cache"
	export COREPACK_NPM_REGISTRY="${COREPACK_NPM_REGISTRY:-${NPM_CONFIG_REGISTRY:-https://registry.npmjs.org}}"
	export npm_config_registry="${COREPACK_NPM_REGISTRY:-${npm_config_registry:-https://registry.npmjs.org}}"
	local _project_dir="$(_get_project_dir)" _yarnver _yarnmajor
	local _pkgjson="${_project_dir}/package.json"
	_yarnver="$(YARN_PKGJSON="${_pkgjson}" node -p "try { require(process.env.YARN_PKGJSON).packageManager?.split('@')[1]?.split(/[+-]/)[0] || '' } catch { '' }" 2>/dev/null || true)"
	_yarnmajor="${_yarnver%%.*}"; _yarnmajor="${_yarnmajor:-0}"
	mkdir -p "${YARN_CACHE_FOLDER}" "${COREPACK_HOME}" "${npm_config_cache}"
	if [[ "${_yarnmajor}" -ge 2 ]] 2>/dev/null || [[ -f "${_project_dir}/.yarnrc.yml" ]]; then
		export YARN_ENABLE_GLOBAL_CACHE=false YARN_ENABLE_MIRROR=false \
			YARN_GLOBAL_FOLDER="${HOME}/.yarn/berry" YARN_NODE_LINKER=node-modules \
			YARN_NM_MODE=hardlinks-local YARN_ENABLE_TELEMETRY=false YARN_ENABLE_SCRIPTS=true \
			YARN_HTTP_TIMEOUT=600000 YARN_HTTP_RETRY=5 \
			YARN_NPM_REGISTRY_SERVER="${YARN_NPM_REGISTRY_SERVER:-${NPM_CONFIG_REGISTRY:-https://registry.yarnpkg.com}}"
		local _yarnhome="${HOME}/.yarn/install"
		mkdir -p "${YARN_GLOBAL_FOLDER}" "${_yarnhome}"
		if [[ -n "${_yarnver}" ]]; then
			npm install -g "@yarnpkg/cli-dist@${_yarnver}" --prefix "${_yarnhome}" --registry "${npm_config_registry}"
			export PATH="${_yarnhome}/bin:${PATH}"
		fi
	else
		export YARN_GLOBAL_FOLDER="${HOME}/.yarn/global" YARN_LINK_FOLDER="${HOME}/.yarn/link" \
			YARN_TEMP_FOLDER="${HOME}/.yarn/tmp" YARN_NETWORK_TIMEOUT=600000 \
			YARN_CHILD_CONCURRENCY="$(nproc)" YARN_FROZEN_LOCKFILE=true \
			YARN_IGNORE_ENGINES=true YARN_PRODUCTION=false \
			YARN_REGISTRY="${NPM_CONFIG_REGISTRY:-https://registry.yarnpkg.com}"
		mkdir -p "${YARN_GLOBAL_FOLDER}" "${YARN_LINK_FOLDER}" "${YARN_TEMP_FOLDER}"
	fi
	local _reg="${NPM_CONFIG_REGISTRY:-https://registry.yarnpkg.com}" _lockfile="${_project_dir}/yarn.lock"
	_reg="${_reg%/}"
	[[ -f "${_lockfile}" ]] && grep -q 'registry.yarnpkg.com' "${_lockfile}" && \
		sed -i "s|https://registry.yarnpkg.com/|${_reg}/|g" "${_lockfile}" || :
}
makedepends+=('imagemagick')
_generate_icons() {
	local _src _dir _max _size
	_src="$(_get_project_dir)/build/icon.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos \
			-resize "${_size}x${_size}^" -gravity center \
			-extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 \
			"${_dir}/${_size}x${_size}/apps/${pkgname%-git}.png"
	done
}
prepare() {
	cd "$(_get_project_dir)"
	_get_electron_version
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-git}/g
	" "${srcdir}/${pkgname%-git}.sh"
	gendesk -q -f -n \
		--pkgname="${pkgname%-git}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Development;Database" \
		--name="${_pkgname}" \
		--exec="${pkgname%-git} %U"
	_ensure_local_nvm
	_set_electron_build_env
	_set_yarn_build_env
	jq --arg ver "${SYSTEM_ELECTRON_VERSION}" '.devDependencies.electron = $ver' package.json > package.json.tmp && mv package.json.tmp package.json
	export NODE_ENV=development
	yarn install
}
build() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_electron_build_env
	_set_yarn_build_env
	export NODE_ENV=production
	yarn run webpack --env BUILD_ENV=production --mode=production
	yarn electron-builder --linux dir -c.electronDist="${ELECTRON_DIST}"
	_delete_other_arch_files
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-git}.sh" "${pkgdir}/usr/bin/${pkgname%-git}"
	install -Dm644 "${srcdir}/${pkgname%-git}.js" -t "${pkgdir}/usr/lib/${pkgname%-git}"
	cp -a "$(_get_app_dir)/resources/." "${pkgdir}/usr/lib/${pkgname%-git}/"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "$(_get_project_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}