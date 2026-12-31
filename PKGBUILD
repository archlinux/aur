# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=data-peek
_pkgname=Data-Peek
pkgver=0.41.3
_electronversion=38
_nodeversion=24
pkgrel=1
pkgdesc="A minimal, fast SQL client desktop application with AI-powered querying. Built for developers who want to quickly peek at their data without the bloat. Supports PostgreSQL, MySQL, and Microsoft SQL Server."
arch=('any')
url="https://www.datapeek.dev/"
_ghurl="https://github.com/Rohithgilla12/data-peek"
license=('MIT')
depends=(
	"electron${_electronversion}"
)
makedepends=(
	'npm'
	'pnpm'
	'nvm'
	'git'
	'gendesk'
	'jq'
)
optdepends=(
	'ollama'
)
source=(
	"${pkgname}-${pkgver}.tar.gz::${_ghurl}/archive/refs/tags/v${pkgver}.tar.gz"
	"${pkgname}.js"
	"${pkgname}.sh"
)
sha256sums=('3bce3d5f43b68e098b7e57908bbebed26aafb20646ede68d1d57a55db9620a05'
            '6f8669417f05944feb8fec340e66e6bef82c13fd85c24fbeb8edb937379bce18'
            '4a62f997517b2b81c28749c9a7d54442d66fb11de1aebe80af0880851d9b012f')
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
	find "${srcdir}" -type f -name "resources.pak" ! -path "*/node_modules/*" -printf '%h\n' 2>/dev/null \
		| while read -r d; do [[ -d "${d}/resources" ]] && { echo "$d"; return 0; }; done
}
_get_electron_version() {
	_electronversion=$(jq -r '.. | (.electron? // empty) | strings' "$(_get_project_dir)/apps/desktop/package.json" 2>/dev/null | sed 's/^[^0-9]*//' | grep -E '^[0-9]' | head -1 | sed 's/\..*//')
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
	export ELECTRON_DIST="/usr/lib/electron${_electronversion}" ELECTRON_OVERRIDE_DIST_PATH="${ELECTRON_DIST}" \
		ELECTRON_SKIP_BINARY_DOWNLOAD=1 ELECTRON_BUILDER_OFFLINE=true SYSTEM_ELECTRON_VERSION="$(electron${_electronversion} -v | sed 's/^v//')"
}
_set_build_cache() {
	export HOME="${srcdir}/.home"
	export XDG_CACHE_HOME="${HOME}/.cache" XDG_CONFIG_HOME="${HOME}/.config" \
		XDG_DATA_HOME="${HOME}/.local/share" XDG_STATE_HOME="${HOME}/.local/state"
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
	local _src="$(_get_project_dir)/apps/desktop/resources/icon.png" _dir="${pkgdir}/usr/share/icons/hicolor"
	local _max; _max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	[[ $_src == *.svg ]] && install -Dm644 "$_src" "${_dir}/scalable/apps/${pkgname}.svg"
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || break
		install -d "${_dir}/${_size}x${_size}/apps" && magick "$_src" -background none \
			-filter Lanczos -resize "${_size}x${_size}^" -gravity center -extent "${_size}x${_size}" \
			-strip -define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname}.png"
	done
}
prepare() {
	cd "$(_get_project_dir)"
	_get_electron_version
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname}/g
	" "${srcdir}/${pkgname}.sh"
	gendesk -q -f -n \
		--pkgname="${pkgname}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Development" \
		--name="${_pkgname}" \
		--exec="${pkgname} %U"
	_ensure_local_nvm
	_set_electron_build_env
	_set_pnpm_build_env
	jq --arg ver "${SYSTEM_ELECTRON_VERSION}" '.devDependencies.electron = $ver' package.json > package.json.tmp && mv package.json.tmp package.json
	find ./ -type f -name "pnpm-lock.yaml" -delete
	export NODE_ENV=development
	pnpm install
}
build() {
	cd "$(_get_project_dir)/apps/desktop"
	_ensure_local_nvm
	_set_electron_build_env
	_set_pnpm_build_env
	export NODE_ENV=production
	pnpm exec electron-vite build
	pnpm -c exec "electron-builder --linux dir -c.electronDist=${ELECTRON_DIST} --config electron-builder.yml"
	_app_dir="$(_get_app_dir)"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 "${srcdir}/${pkgname}.js" -t "${pkgdir}/usr/lib/${pkgname}/resources/"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname}/resources/"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "$(_get_project_dir)/LICENSE.md" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}