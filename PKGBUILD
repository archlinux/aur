# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=sodam-git
_pkgname=SodaM
pkgver=0.4.4.r1.g2798506
pkgrel=1
pkgdesc="Native Qishui Music desktop client built with GPUI."
arch=('any')
url="https://sodahub-org.github.io/sodam"
_ghurl="https://github.com/sodahub-org/sodam"
license=('AGPL-3.0-or-later')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
depends=(
	'glibc'
	'alsa-lib'
	'libxkbcommon-x11'
	'dbus'
	'hicolor-icon-theme'
	'libpipewire'
	'fontconfig'
)
makedepends=(
	'git'
	'rustup'
)
source=("${pkgname%-git}.git::git+${_ghurl}.git")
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
	_src="$(_get_project_dir)/crates/${pkgname%-git}/assets/brand/${pkgname%-git}-icon-macos.png"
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
	sed -i "s/^Exec=.*/Exec=${pkgname%-git}/g" "packaging/arch/${pkgname%-git}.desktop"
	_set_rust_build_env
	rustup toolchain install stable
	rustup default stable
}
build() {
	cd "$(_get_project_dir)"
	_set_rust_build_env
	cargo build --release --locked --workspace
}
package() {
	install -Dm755 "$(_get_project_dir)/target/release/${pkgname%-git}" -t "${pkgdir}/usr/bin"
	_generate_icons
	install -Dm755 "$(_get_project_dir)/packaging/arch/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications/"
}