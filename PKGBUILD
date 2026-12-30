# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=deepchat-git
_pkgname=DeepChat
pkgver=1.2.1.r0.g33e1cf4
_electronversion=43
_nodeversion=24
pkgrel=1
pkgdesc="A smart assistant that connects powerful AI to your personal world."
arch=('any')
url="https://deepchat.thinkinai.xyz/"
_ghurl="https://github.com/ThinkInAIXYZ/deepchat"
license=('Apache-2.0')
provides=("${pkgname%-git}=${pkgver%.r*}")
conflicts=("${pkgname%-git}")
depends=(
	"electron${_electronversion}"
	'python'
	'python-defusedxml'
	'python-pillow'
	'python-yaml'
	'python-lxml'
	'python-six'
	'nodejs'
	'uv'
)
makedepends=(
	'npm'
	'nvm'
	'git'
	'gendesk'
	'jq'
)
source=(
	"${pkgname//-/.}::git+${_ghurl}.git"
	"${pkgname%-git}.js"
	"${pkgname%-git}.sh"
)
sha256sums=('SKIP'
			'6f8669417f05944feb8fec340e66e6bef82c13fd85c24fbeb8edb937379bce18'
			'4a62f997517b2b81c28749c9a7d54442d66fb11de1aebe80af0880851d9b012f')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${pkgname%-git}.git"
}
pkgver() {
	cd "$(_get_project_dir)" || return 1
	set -o pipefail
	git describe --long --tags --abbrev=7 2>/dev/null |
		sed 's/^[vV]\([0-9]\)/\1/;s/\([^-]*-g\)/r\1/;s/-/./g' ||
		printf 'r%s.%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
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
	_electronversion=$(jq -r '.. | (.electron? // empty) | strings' "$(_get_project_dir)/package.json" 2>/dev/null | sed 's/^[^0-9]*//' | grep -E '^[0-9]' | head -1 | sed 's/\..*//')
	[[ "$_electronversion" =~ ^[0-9] ]] || return 1 ; echo -e "Electron version: \033[1;32m${_electronversion}\033[0m"
}
_delete_other_arch_files() {
	_arch_regex='darwin|macos|osx|android|bsd|musl|loong|riscv|win32|win64|ia32'; _target_dir="${_app_dir}/resources"
	[[ ${CARCH:-} == aarch64 ]] && _arch_regex+='|x64|amd64|x86_64' || _arch_regex+='|arm64|aarch64|armv[67]l?'
	_regex_full=".*/([^/]*[^[:alnum:]])?(${_arch_regex})([^[:alnum:]].*)?$"
	find "${_target_dir}" -mindepth 1 -regextype posix-extended \
		\( -ipath '*/assets/*' -o -ipath '*/icons/*' -o -ipath '*/locales/*' -o -ipath '*.appiconset*' -o -ipath '*.iconset*' \) -prune -o \
		\( \( -type d -o \( -type f \( -name '*.node' -o -name '*.so*' -o -name '*.dll' -o -name '*.dylib' -o -name '*.exe' -o -name '*.lib' \) \) \) -iregex "${_regex_full}" \
		-o \( -type f -iregex '.*/(app-update\.yml|default_app\.asar|package-type|apparmor-profile)$' -o -type f \( -iname '*.exe' -o -iname '*.dll' \) \) \) -prune -exec rm -rf -- {} +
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
	export PNPM_HOME="${HOME}/.pnpm" COREPACK_HOME="${HOME}/.corepack" npm_config_cache="${HOME}/.npm_cache" PATH="${HOME}/.pnpm/bin:${PATH}"
	export COREPACK_NPM_REGISTRY="${COREPACK_NPM_REGISTRY:-${NPM_CONFIG_REGISTRY:-https://registry.npmjs.org}}"
	export npm_config_registry="${COREPACK_NPM_REGISTRY}" pnpm_config_registry="${COREPACK_NPM_REGISTRY}"
	mkdir -p "${PNPM_HOME}"/{bin,global,state} "${HOME}/.pnpm_cache" "${HOME}/.pnpm_store" "${COREPACK_HOME}" "${npm_config_cache}"
	for _pnpm_config_setting in cache_dir="${HOME}/.pnpm_cache" store_dir="${HOME}/.pnpm_store" global_dir="${HOME}/.pnpm/global" state_dir="${HOME}/.pnpm/state" node_linker=hoisted minimum_release_age=0 update_notifier=false block_exotic_subdeps=false strict_dep_builds=false; do
		export "npm_config_${_pnpm_config_setting}" "pnpm_config_${_pnpm_config_setting}"; done
	_pnpm_package_json="$(_get_project_dir)/package.json"
	_pnpm_version="${_pnpmver:-$(grep -o '"packageManager"[^,]*' "${_pnpm_package_json}" 2>/dev/null | grep -oE 'pnpm@[^"+]+' | head -n1 | sed 's/^pnpm@//')}"; [ -n "${_pnpm_version}" ] || _pnpm_version="$(grep -oE '"pnpm"[[:space:]]*:[[:space:]]*"[^"]+"' "${_pnpm_package_json}" 2>/dev/null | grep -oE '[0-9][0-9.]*' | head -n1)"
	if [ -n "${_pnpm_version}" ]; then npm install -g "pnpm@${_pnpm_version}" --prefix "${PNPM_HOME}" --registry "${COREPACK_NPM_REGISTRY}"; fi
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_project_dir)/resources/icon.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	[[ "${_src}" == *.svg ]] && install -Dm644 "${_src}" "${_dir}/scalable/apps/${pkgname%-bin}.svg"
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-git}.png"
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
		--categories="Utility" \
		--name="${_pkgname}" \
		--exec="${pkgname%-git} %U"
	_ensure_local_nvm
	_set_electron_build_env
	_set_pnpm_build_env
	jq --arg ver "${SYSTEM_ELECTRON_VERSION}" '.devDependencies.electron = $ver' package.json > package.json.tmp && mv package.json.tmp package.json
	cp .env.example .env
	export NODE_ENV=development
	pnpm install --ignore-scripts
	pnpm run install:sharp
}
build() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_electron_build_env
	_set_pnpm_build_env
	_archbuild=$([[ "${CARCH}" == "aarch64" ]] && echo arm64 || echo x64)
	_archrem=$([[ "${CARCH}" == "aarch64" ]] && echo x64 || echo arm)
	export NODE_ENV=production
	pnpm run build
	pnpm run plugin:bundle:clean
	pnpm run plugin:bundle -- --name cua --platform linux --arch "${_archbuild}"
	pnpm run plugin:bundle -- --name feishu --platform linux --arch "${_archbuild}"
	pnpm run plugin:bundle -- --name nowledge-mem --platform linux --arch "${_archbuild}"
	pnpm run plugin:bundle -- --name memcode --platform linux --arch "${_archbuild}"
	pnpm run installRuntime:duckdb:vss:linux:"${_archbuild}"
	pnpm -c exec "electron-builder --linux dir -c.electronDist=${ELECTRON_DIST} --config electron-builder.yml"
	_app_dir="$(_get_app_dir)"
	_delete_other_arch_files
	ln -sf "/usr/bin/uv" "${_app_dir}/resources/app.asar.unpacked/runtime/uv/uv"
	ln -sf "/usr/bin/uvx" "${_app_dir}/resources/app.asar.unpacked/runtime/uv/uvx"
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-git}.sh" "${pkgdir}/usr/bin/${pkgname%-git}"
	install -Dm644 "${srcdir}/${pkgname%-git}.js" -t "${pkgdir}/usr/lib/${pkgname%-git}/resources"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname%-git}/resources/"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications"
}