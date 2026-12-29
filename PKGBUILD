# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=switchhosts-git
_pkgname=SwitchHosts
pkgver=5.0.4.r0.g51c4d9a
_nodeversion=24
pkgrel=1
pkgdesc="An app for managing hosts file,and switch hosts quickly !"
arch=('any')
url="https://switchhosts.app/"
_ghurl="https://github.com/oldj/SwitchHosts"
license=('Apache-2.0')
conflicts=("${pkgname%-git}")
provides=("${pkgname%-git}=${pkgver%.r*}")
depends=(
	'gtk3'
	'gdk-pixbuf2'
	'webkit2gtk-4.1'
	'libappindicator'
	'libayatana-appindicator'
)
makedepends=(
	'gendesk'
	'nvm'
	'npm'
	'jq'
	'git'
	'librsvg'
	'patchelf'
)
source=("${pkgname//-/.}::git+${_ghurl}.git")
sha256sums=('SKIP')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${pkgname%-git}.git"
}
_get_app_dir() {
	printf '%s\n' "$(_get_project_dir)/src-tauri/target/release"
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
_set_build_cache() {
	export HOME="${srcdir}/.home"
	export XDG_CACHE_HOME="${HOME}/.cache"
	export XDG_CONFIG_HOME="${HOME}/.config"
	export XDG_DATA_HOME="${HOME}/.local/share"
	export XDG_STATE_HOME="${HOME}/.local/state"
	mkdir -p "${HOME}" "${XDG_CACHE_HOME}" "${XDG_CONFIG_HOME}" "${XDG_DATA_HOME}" "${XDG_STATE_HOME}"
}
_set_npm_build_env() {
	_set_build_cache
	export npm_config_cache="${HOME}/.npm_cache"
	export COREPACK_NPM_REGISTRY="${COREPACK_NPM_REGISTRY:-${NPM_CONFIG_REGISTRY:-https://registry.npmjs.org}}"
	export COREPACK_HOME="${HOME}/.corepack"
	export npm_config_audit=false
	local _nodever; _nodever=$(node -v | sed 's/^v//')
	export npm_config_nodedir="${srcdir}/.nvm/versions/node/v${_nodever}"
	export npm_config_registry="${NPM_CONFIG_REGISTRY:-${npm_config_registry:-https://registry.npmjs.org}}"
	mkdir -p "${npm_config_cache}" "${COREPACK_HOME}"
}
_set_rust_build_env() {
	_set_build_cache
	export RUSTUP_HOME="${HOME}/.rustup"
	export CARGO_HOME="${HOME}/.cargo"
	export CARGO_NET_GIT_FETCH_WITH_CLI=true
	export CARGO_NET_RETRY=5
	export CARGO_HTTP_MULTIPLEXING=false
	export CARGO_INCREMENTAL=0
	export CARGO_TERM_COLOR=never
	export CARGO_PROFILE_RELEASE_STRIP=symbols
	mkdir -p "${RUSTUP_HOME}" "${CARGO_HOME}"
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_project_dir)/assets/icon.png"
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
	gendesk -q -f -n \
		--pkgdesc="${pkgdesc}" \
		--categories="Utility" \
		--pkgname="${pkgname%-git}" \
		--name="${_pkgname}" \
		--exec="${pkgname%-git} %U"
	_ensure_local_nvm
	_set_rust_build_env
	_set_npm_build_env
	jq '.bundle.active = false' src-tauri/tauri.conf.json > tmp.json && mv tmp.json src-tauri/tauri.conf.json
	rustup update stable
	rustup default stable
	export NODE_ENV=development
	npm install --legacy-peer-deps
}
build() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_rust_build_env
	_set_npm_build_env
	export NODE_ENV=production
	npm run tauri:build
}
package() {
	install -Dm755 "$(_get_app_dir)/"{"${pkgname%-git}",swh_helper} -t "${pkgdir}/usr/bin"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications"
}