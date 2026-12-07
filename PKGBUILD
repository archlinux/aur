# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor: Mikel Pintado <mikelaitornube2010@gmail.com>
_appname=nuclear
pkgname="${_appname}-player"
_pkgname='Nuclear Player'
_debname="com.${pkgname//-/}.Nuclear"
pkgver=1.58.0
_nodeversion=26
pkgrel=1
pkgdesc="Streaming music player that finds free music for you."
arch=('any')
url="https://nuclearplayer.com/"
_ghurl="https://github.com/nukeop/nuclear"
license=('AGPL-3.0-only')
depends=(
	'webkit2gtk-4.1'
	'libsoup3'
	'gtk3'
	'wavpack'
	'gst-plugins-good'
	'gst-plugins-base'
	'sqlite'
	'zstd'
)
makedepends=(
	'pnpm'
	'nvm'
	'rustup'
	'jq'
	'git'
	'imagemagick'
)
optdepends=(
	'gst-plugins-bad: Additional media codec support'
	'gst-plugins-ugly: Patented codec support'
	'gst-libav: FFmpeg-based codec support'
)
options=(
	'!strip'
	'!lto'
	'!debug'
)
source=("${pkgname}-${pkgver}.tar.gz::${_ghurl}/archive/refs/tags/player@${pkgver}.tar.gz")
sha256sums=('c2ee8bcd7cd43c62e28974e25afc93e2dfd299b20563d05ef6f4379786d22f47')
_ensure_local_nvm() {
	local NVM_DIR="${srcdir}/.nvm"
	source /usr/share/nvm/init-nvm.sh || [[ $? != 1 ]]
	nvm install "${_nodeversion}"
	nvm use "${_nodeversion}"
}
_get_project_dir() {
	local d
	while IFS= read -r d; do
		find "$d" -name "package.json" ! -path "*/node_modules/*" 2>/dev/null | grep -q . && { echo "$d"; return; }
	done < <(find "${srcdir}" -maxdepth 1 -mindepth 1 -type d ! -name '.*')
}
_get_app_dir() {
	find "$(_get_project_dir)" -type d -path '*/src-tauri/target/release' \
		-exec sh -c 'for f in "$1"/*; do [ -f "$f" ] && [ -x "$f" ] && exit 0; done; exit 1' _ {} \; \
		-print -quit 2>/dev/null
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
	mkdir -p "${PNPM_HOME}" "${pnpm_config_cache_dir}" "${pnpm_config_store_dir}" "${pnpm_config_global_dir}" "${pnpm_config_state_dir}" "${COREPACK_HOME}" "${npm_config_cache}"
	export PATH="${PNPM_HOME}:${PATH}"
	local _pkgjson="$(_get_project_dir)/package.json" _ver
	_ver="${_pnpmver:-$(grep -o '"packageManager"[^,]*' "${_pkgjson}" 2>/dev/null | grep -oE 'pnpm@[^"+]+' | head -n1 | sed 's/^pnpm@//')}"
	[ -n "${_ver}" ] || _ver="$(grep -oE '"pnpm"[[:space:]]*:[[:space:]]*"[^"]+"' "${_pkgjson}" 2>/dev/null | grep -oE '[0-9][0-9.]*' | head -n1)"
	[ -n "${_ver}" ] && npm install -g "pnpm@${_ver}" --prefix "${HOME}/.pnpm" --registry "${COREPACK_NPM_REGISTRY}" || :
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
_generate_icons() {
	local _src="$(_get_project_dir)/packages/player/src-tauri/icons/icon.png" _s _max _last=0 _sizes=()
	_max=$(magick identify -format '%[fx:min(w,h)]' "${_src}") || return 1
	for (( _s=16; _s<=_max; _s*=2 )); do
		_sizes+=("$_s"); _last=$_s; (( _s<=64 && _s*3/2<=_max )) && { _sizes+=("$((_s*3/2))"); _last=$((_s*3/2)); }
	done
	for _s in "${_sizes[@]}"; do
		install -d "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps"; magick "${_src}" -background none -filter Lanczos -resize "${_s}x${_s}^" -gravity center -extent "${_s}x${_s}" -strip -define png:compression-level=9 "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/${pkgname}.png"
	done
}
prepare() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_rust_build_env
	_set_pnpm_build_env
	sed -i -e "
		s/Exec=nuclear-music-player/Exec=${pkgname}/g
		s/Icon=${_debname}/Icon=${pkgname}/g
	" "packages/player/src-tauri/resources/${_debname}.desktop"
	sed -i "s/${_debname}/${pkgname}/g" "packages/player/src-tauri/resources/${_debname}.metainfo.xml"
	jq -r '
		.bundle.active = false |
		.mainBinaryName = "'"${pkgname}"'"
	' packages/player/src-tauri/tauri.conf.json > tmp.json && mv tmp.json packages/player/src-tauri/tauri.conf.json
	rustup update stable
	rustup default stable
	export NODE_ENV=development
	pnpm add -D node-addon-api node-gyp
	pnpm install --no-frozen-lockfile
	ln -s ../../../node_modules/tw-animate-css packages/player/node_modules/tw-animate-css

}
build() {
	cd "$(_get_project_dir)"
	_ensure_local_nvm
	_set_rust_build_env
	_set_pnpm_build_env
	export NODE_ENV=production
	export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
	export ZSTD_SYS_USE_PKG_CONFIG=1
	for pkg in model website i18n themes hifi ui plugin-sdk storybook player; do
		msg2 "Building ${pkg}..."
		cd "$(_get_project_dir)/packages/${pkg}"
		echo y | pnpm run build || {
			error "Failed to build ${pkg}"
			return 1
		}
	done
}
package() {
	install -Dm755 "$(_get_app_dir)/${pkgname}" -t "${pkgdir}/usr/bin"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/packages/player/src-tauri/resources/${_debname}.desktop" \
		"${pkgdir}/usr/share/applications/${pkgname}.desktop"
	install -Dm644 "$(_get_project_dir)/packages/player/src-tauri/resources/${_debname}.metainfo.xml" \
		"${pkgdir}/usr/share/metainfo/${pkgname}.metainfo.xml"
}