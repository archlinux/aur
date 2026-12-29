# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=mdeditor
_pkgname=MdEditor
pkgver=0.4.18
pkgrel=1
pkgdesc="A markdown WYSIWYG editor built with rust + egui, inspired by Typora and MarkText."
arch=('any')
url="https://gitee.com/mr-wb/mdeditor"
license=('LicenseRef-unknown')
conflicts=("${pkgname}")
depends=(
	'xdg-desktop-portal'
)
makedepends=(
	'git'
	'rustup'
	'gendesk'
)
source=(
	"${pkgname}-${pkgver}.zip::${url}/repository/archive/v${pkgver}.zip"
)
sha256sums=('9b5fc1b56e59aa83c329b1c496ad6f484b78c8630648cdd88b9a39cfb4ca29e7')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${pkgname}-v${pkgver}"
}
_get_app_dir() {
	printf '%s\n' "$(_get_project_dir)/target/release"
}
_set_build_cache() {
	export HOME="${srcdir}/.home"
	export XDG_CACHE_HOME="${HOME}/.cache"
	export XDG_CONFIG_HOME="${HOME}/.config"
	export XDG_DATA_HOME="${HOME}/.local/share"
	export XDG_STATE_HOME="${HOME}/.local/state"
	mkdir -p "${HOME}" "${XDG_CACHE_HOME}" "${XDG_CONFIG_HOME}" "${XDG_DATA_HOME}" "${XDG_STATE_HOME}"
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
	_src="$(_get_project_dir)/assets/icon-256.png"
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
	_set_rust_build_env
	sed -i "s/^Exec=.*/Exec=${pkgname} %f/g" "installer/linux/${pkgname}.desktop.in"
	rustup update stable
	rustup default stable
}
build() {
	cd "$(_get_project_dir)"
	_set_rust_build_env
	cargo build --release
}
package() {
	install -Dm755 "$(_get_project_dir)/${pkgname}" -t "${pkgdir}/usr/bin"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/installer/linux/${pkgname}.desktop.in" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
}