# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_pkgname=draw.io
pkgname="${_pkgname//./}-desktop-git"
pkgver=33.0.6.r0.g144bbc6
_electronversion=45
_nodeversion=24
pkgrel=1
pkgdesc="A diagramming and whiteboarding desktop app based on Electron that wraps the core draw.io editor."
arch=('any')
url="https://www.diagrams.net/"
_ghurl="https://github.com/jgraph/drawio-desktop"
license=('Apache-2.0')
provides=("${pkgname%-git}=${pkgver}")
conflicts=("${pkgname%-git}")
depends=(
	"electron${_electronversion}"
)
makedepends=(
	'gendesk'
	'git'
	'bun'
	'nvm'
	'jq'
)
source=(
	"${pkgname%-git}.git::git+${_ghurl}.git"
	"${pkgname%-git}.xml"
	"${pkgname%-git}.js"
	"${pkgname%-git}.sh"
)
sha256sums=('SKIP'
            'a4e054e91cdbea6fe37c0767460816a951bc7876b5855752898f6575d15f23e6'
            'a110ef36cd7a1bedb46b8d137f3a5e273d11c78cc1d24ce78983319ae70fa218'
            '739eaf5396ac7f1373d907904f068e8a10a18ef91af7c35ca05adbff46322c97')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${pkgname%-git}.git"
}
pkgver() {
	cd "$(_get_project_dir)" || return 1
	_pkver_tag=$(while IFS= read -r _tag; do printf '%s\t%s\n' "${_tag#[vV]}" "${_tag}"; done < <(git tag --list | grep -E '^[vV]?[0-9]+(\.[0-9]+)+(-[0-9A-Za-z][0-9A-Za-z.-]*)?$' || :) | sort -t$'\t' -k1,1Vr | head -n1 | cut -f2)
	_pkver_count=$(git rev-list --count "${_pkver_tag:+${_pkver_tag}..}HEAD");_pkver_short=$(git rev-parse --short=7 HEAD)
	_pkver_version=${_pkver_tag#[vV]}; _pkver_version=${_pkver_version//-/_}
	[[ -n ${_pkver_tag} ]] && printf '%s.r%s.g%s\n' "${_pkver_version}" "${_pkver_count}" "${_pkver_short}" || printf 'r%s.%s\n' "${_pkver_count}" "${_pkver_short}"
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
	local r='darwin|macos|osx|android|bsd|musl|loong|riscv|win32|win64|ia32' x;
	[[ -d ${_app_dir}/resources ]] && a+=/resources
	[[ ${CARCH:-} == aarch64 ]] && r+='|x64|amd64|x86_64' || r+='|arm64|aarch64|armv[67]l?'
	x=".*/([^/]*[^[:alnum:]])?($r)([^[:alnum:]].*)?$"
	find "${_app_dir}" -mindepth 1 -regextype posix-extended \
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
_set_bun_build_env() {
	_set_build_cache
	export BUN_INSTALL_CACHE_DIR="${HOME}/.bun/cache"
	export BUN_INSTALL_GLOBAL_DIR="${HOME}/.bun/global"
	export BUN_INSTALL_BIN="${HOME}/.bun/bin"
	export BUN_RUNTIME_TRANSPILER_CACHE_PATH="${HOME}/.bun/transpiler-cache"
	export BUN_CONFIG_SKIP_SAVE_LOCKFILE=1
	export BUN_CONFIG_SKIP_LOAD_LOCKFILE=1
	export DO_NOT_TRACK=1
	mkdir -p "${BUN_INSTALL_CACHE_DIR}" "${BUN_INSTALL_GLOBAL_DIR}" "${BUN_INSTALL_BIN}" "${BUN_RUNTIME_TRANSPILER_CACHE_PATH}"
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_project_dir)/build/1024x1024.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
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
	cd "$(_get_project_dir)"
	_get_electron_version
	sed -i -e "
		s/@electronversion@/${_electronversion}/g
		s/@appname@/${pkgname%-git}/g
	" "${srcdir}/${pkgname%-git}.sh"
	gendesk -q -f -n \
		--pkgname="${pkgname%-git}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Graphics" \
		--name="${_pkgname}" \
		--exec="${pkgname%-git} %U" \
		--mimetypes="application/vnd.jgraph.mxfile;application/vnd.ms-visio.drawing.main+xml"
	_ensure_local_nvm
	_set_electron_build_env
	_set_bun_build_env
	sed -i "/StartupWMClass/d" electron-builder-linux-mac.json
	jq --arg ver "${SYSTEM_ELECTRON_VERSION}" '.devDependencies.electron = $ver' package.json > package.json.tmp && mv package.json.tmp package.json
	git submodule update --depth=1 --init --recursive
	cd "$(_get_project_dir)/drawio"
	rm -rf docs etc src/main/java src/main/webapp/connect src/main/webapp/service-worker* src/main/webapp/workbox-*
	cd "$(_get_project_dir)/drawio/src/main/webapp/js"
	rm -rf atlas-viewer.min.js atlas.min.js cryptojs deflate dropbox embed* freehand integrate.min.js jquery jszip \
		mermaid onedrive orgchart reader.min.js rough sanitizer shapes.min.js simplepeer spin viewer-static.min.js viewer.min.js
	cd "$(_get_project_dir)"
	export NODE_ENV=development
	bun install
}
build() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_electron_build_env
	_set_bun_build_env
	export NODE_ENV=development
	bun run sync
	bunx electron-builder --linux dir -c.electronDist="${ELECTRON_DIST}" --config=electron-builder-linux-mac.json
	_app_dir="$(_get_app_dir)"
	_delete_other_arch_files
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-git}.sh" "${pkgdir}/usr/bin/${pkgname%-git}"
	install -Dm644 "${srcdir}/${pkgname%-git}.js" -t "${pkgdir}/usr/lib/${pkgname%-git}"
	cp -a "${_app_dir}/resources/." "${pkgdir}/usr/lib/${pkgname%-git}/"
	install -Dm644 "$(_get_project_dir)/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
	install -Dm644 "${srcdir}/${pkgname%-git}.xml" -t "${pkgdir}/usr/share/mime/packages"
}