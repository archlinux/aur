# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=remotrix-git
_pkgname=Remotrix
pkgver=0.6.0.r0.g2cfbac1
pkgrel=1
pkgdesc="A Rust-native desktop download manager inspired by Motrix, built with the iced GUI framework."
arch=('x86_64')
url="https://github.com/lazy1104/Remotrix"
license=('MIT')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
depends=(
	'glibc'
	'gtk3'
)
makedepends=(
	'git'
	'rustup'
	'gendesk'
)
source=("${pkgname%-git}.git::git+${url}.git")
sha256sums=('SKIP')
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
_set_build_cache() {
	export HOME="${srcdir}/.home"
	export XDG_CACHE_HOME="${HOME}/.cache" XDG_CONFIG_HOME="${HOME}/.config" \
		XDG_DATA_HOME="${HOME}/.local/share" XDG_STATE_HOME="${HOME}/.local/state"
	mkdir -p "${HOME}" "${XDG_CACHE_HOME}" "${XDG_CONFIG_HOME}" "${XDG_DATA_HOME}" "${XDG_STATE_HOME}"
}
_set_rust_build_env() {
	_set_build_cache
	export RUSTUP_HOME="${HOME}/.rustup" CARGO_HOME="${HOME}/.cargo" \
		CARGO_{NET_GIT_FETCH_WITH_CLI=true,NET_RETRY=5,HTTP_MULTIPLEXING=false} \
		CARGO_{INCREMENTAL=0,TERM_COLOR=never,PROFILE_RELEASE_STRIP=symbols}
	mkdir -p "${RUSTUP_HOME}" "${CARGO_HOME}"
}
makedepends+=('imagemagick')
_generate_icons() {
	local _src="$(_get_project_dir)/assets/icon.png" _dir="${pkgdir}/usr/share/icons/hicolor"
	local _max; _max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	[[ $_src == *.svg ]] && install -Dm644 "$_src" "${_dir}/scalable/apps/${pkgname%-git}.svg"
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || break
		install -d "${_dir}/${_size}x${_size}/apps" && magick "$_src" -background none \
			-filter Lanczos -resize "${_size}x${_size}^" -gravity center -extent "${_size}x${_size}" \
			-strip -define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-git}.png"
	done
}
build() {
	cd "$(_get_project_dir)"
	_set_rust_build_env
	gendesk -q -f -n \
		--pkgname="${pkgname%-git}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Network" \
		--name="${_pkgname}" \
		--exec="${pkgname%-git} %U"
	rustup toolchain install stable
	rustup default stable
	cargo build --profile dist --locked
}
package() {
	install -Dm755 "$(_get_project_dir)/target/dist/${pkgname%-git}" -t "${pkgdir}/usr/bin"
	_generate_icons
	install -Dm755 "$(_get_project_dir)/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications/"
	install -Dm644 "$(_get_project_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}