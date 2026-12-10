# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=siyuan-git
pkgver=3.9.0.r0.gb490d02
_electronversion=44
_nodeversion=24
pkgrel=1
pkgdesc="An open-source, privacy-first, self-hosted knowledge workspace where humans and AI agents work together.开源、隐私优先、自托管的知识工作空间，让人与智能体在此协作"
arch=('x86_64')
url="https://b3log.org/siyuan"
_ghurl="https://github.com/siyuan-note/siyuan"
license=('AGPL-3.0-only')
conflicts=(
	"${pkgname%-git}"
	"${pkgname%-git}-note"
)
provides=(
	"${pkgname%-git}"
)
depends=(
	"electron${_electronversion}"
)
makedepends=(
	'gendesk'
	'git'
	'nvm'
	'npm'
	'go'
	'pnpm'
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
_set_pnpm_build_env() {
	_set_build_cache
	export PNPM_HOME="${HOME}/.pnpm/bin" pnpm_config_cache_dir="${HOME}/.pnpm_cache" \
		pnpm_config_store_dir="${HOME}/.pnpm_store" pnpm_config_global_dir="${HOME}/.pnpm/global" \
		pnpm_config_state_dir="${HOME}/.pnpm/state" pnpm_config_node_linker=hoisted \
		pnpm_config_minimum_release_age=0 pnpm_config_update_notifier=false \
		pnpm_config_block_exotic_subdeps=false pnpm_config_strict_dep_builds=false \
		COREPACK_HOME="${HOME}/.corepack" npm_config_cache="${HOME}/.npm_cache"
	export COREPACK_NPM_REGISTRY="${COREPACK_NPM_REGISTRY:-${NPM_CONFIG_REGISTRY:-https://registry.npmjs.org}}"
	export npm_config_registry="${COREPACK_NPM_REGISTRY}"
	mkdir -p "${PNPM_HOME}" "${pnpm_config_cache_dir}" "${pnpm_config_store_dir}" \
		"${pnpm_config_global_dir}" "${pnpm_config_state_dir}" "${COREPACK_HOME}" "${npm_config_cache}"
	export PATH="${PNPM_HOME}:${PATH}"
	local _pkgjson="$(_get_project_dir)/package.json" _ver
	_ver="${_pnpmver:-$(grep -o '"packageManager"[^,]*' "${_pkgjson}" 2>/dev/null | grep -oE 'pnpm@[^"+]+' | head -n1 | sed 's/^pnpm@//')}"
	[ -n "${_ver}" ] || _ver="$(grep -oE '"pnpm"[[:space:]]*:[[:space:]]*"[^"]+"' "${_pkgjson}" 2>/dev/null | grep -oE '[0-9][0-9.]*' | head -n1)"
	[ -n "${_ver}" ] && npm install -g "pnpm@${_ver}" --prefix "${HOME}/.pnpm" --registry "${COREPACK_NPM_REGISTRY}" || :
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
	local _src="$(_get_project_dir)/app/src/assets/icon/512x512.png" _max _size
	local _dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-git}.png"
	done
}
prepare() {
	cd "$(_get_project_dir)/app"
	_get_electron_version
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-git}/g
	" "${srcdir}/${pkgname%-git}.sh"
	_ensure_local_nvm
	_set_electron_build_env
	_set_pnpm_build_env
	_set_go_build_env
	gendesk -q -f -n \
		--pkgname="${pkgname%-git}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Office" \
		--name="${pkgname%-git}" \
		--exec="${pkgname%-git} %U" \
		--custom="Name[zh_CN]=思源笔记"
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
	_delete_other_arch_files
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-git}.sh" "${pkgdir}/usr/bin/${pkgname%-git}"
	install -Dm644 "${srcdir}/${pkgname%-git}.js" -t "${pkgdir}/usr/lib/${pkgname%-git}"
	cp -a "$(_get_app_dir)/resources/." "${pkgdir}/usr/lib/${pkgname%-git}/"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/app/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications"
}