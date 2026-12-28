# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor: Xiaozhu1337 <nihaoaheheda@gmail.com>
pkgname=siyuan
_pkgname=SiYuan
pkgver=3.9.1
_electronversion=45
_nodeversion=24
pkgrel=1
pkgdesc="A privacy-first, self-hosted, fully open source personal knowledge management software, written in typescript and golang."
arch=(
	'aarch64'
	'x86_64'
)
url="https://b3log.org/siyuan"
_ghurl="https://github.com/siyuan-note/siyuan"
license=('AGPL-3.0-only')
conflicts=(
	"${pkgname}"
	"${pkgname}-note"
)
provides=("${pkgname}")
depends=(
	"electron${_electronversion}"
)
makedepends=(
	'gendesk'
	'nvm'
	'npm'
	'go'
	'pnpm'
	'git'
	'jq'
)
source=(
	"${pkgname}-${pkgver}.tar.gz::${_ghurl}/archive/refs/tags/v${pkgver}.tar.gz"
	"${pkgname}.js"
	"${pkgname}.sh"
)
sha256sums=('e756c8c4cde5b2210ee3ab201d1b765c9872740ddf3781a878c1f5d6051e69dc'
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
	_electronversion=$(jq -r '.. | (.electron? // empty) | strings' "$(_get_project_dir)/app/package.json" 2>/dev/null | sed 's/^[^0-9]*//' | grep -E '^[0-9]' | head -1 | sed 's/\..*//')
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
_set_go_build_env() {
	_set_build_cache
	export GOPATH="${HOME}/go" GOCACHE="${HOME}/go-build" GOENV="${HOME}/go/env"
	export CGO_CPPFLAGS="${CPPFLAGS}" CGO_CFLAGS="${CFLAGS}" CGO_CXXFLAGS="${CXXFLAGS}" CGO_LDFLAGS="${LDFLAGS}"
	export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw" GOTOOLCHAIN=local GOWORK=off
	mkdir -p "${GOCACHE}" "$(dirname "${GOENV}")" && : > "${GOENV}"
	export PATH="${GOPATH}/bin:${PATH}"
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_project_dir)/app/src/assets/icon/512x512.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname}.png"
	done
}
prepare() {
	cd "$(_get_project_dir)/app"
	_get_electron_version
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname}/g
	" "${srcdir}/${pkgname}.sh"
	gendesk -q -f -n \
		--pkgname="${pkgname}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Office" \
		--name="${pkgname}" \
		--exec="${pkgname} %U" \
		--custom="Name[zh_CN]=思源笔记"
	_ensure_local_nvm
	_set_electron_build_env
	_set_pnpm_build_env
	_set_go_build_env
	jq --arg ver "${SYSTEM_ELECTRON_VERSION}" '.devDependencies.electron = $ver' package.json > package.json.tmp && mv package.json.tmp package.json
	export NODE_ENV=development
	pnpm install --no-frozen-lockfile
}
build() {
	cd "$(_get_project_dir)/app"
	_ensure_local_nvm
	_set_electron_build_env
	_set_pnpm_build_env
	_set_go_build_env
	export NODE_ENV=production
	pnpm run build
	local _archbuild=$([[ "${CARCH}" == "aarch64" ]] && echo linux-arm64 || echo linux)
	cd "$(_get_project_dir)/kernel"
	go build --tags fts5 -o "../app/kernel-${_archbuild}/${_pkgname}-Kernel" -v -ldflags "-s -w -X github.com/siyuan-note/siyuan/kernel/util.Mode=prod"
	cd "$(_get_project_dir)/app"
	unset CGO_CFLAGS CGO_CXXFLAGS CGO_CPPFLAGS CGO_LDFLAGS
	pnpm -c exec "electron-builder --linux dir -c.electronDist=${ELECTRON_DIST} --config electron-builder-${_archbuild}.yml "
	_app_dir="$(_get_app_dir)"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 "${srcdir}/${pkgname}.js" -t "${pkgdir}/usr/lib/${pkgname}/resources/"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname}/resources/"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/app/${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
}