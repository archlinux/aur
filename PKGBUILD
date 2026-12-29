# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=kestray-git
pkgver=0.0.4.r0.g8f0821e
pkgrel=1
pkgdesc="Local desktop full-text search software.一款完全运行在本机的桌面搜索客户端"
arch=(
	'aarch64'
	'x86_64'
)
url="https://kestray.wl.do"
_ghurl="https://github.com/Ciao1019/kestray"
license=('AGPL-3.0-or-later')
conflicts=("${pkgname%-git}")
provides=("${pkgname%-git}=${pkgver%.r*}")
depends=(
	'glibc'
	'hicolor-icon-theme'
	'webkitgtk-6.0'
)
makedepends=(
	'git'
	'go>=1.27.3'
)
optdepends=(
	'ffmpeg'
	'gtk4-layer-shell'
	'ollama'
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
_set_go_build_env() {
	_set_build_cache
	export GOPATH="${HOME}/go" GOCACHE="${HOME}/go-build" GOENV="${HOME}/go/env"
	export GOPROXY="${GOPROXY:-https://goproxy.cn,direct}"
	export CGO_CPPFLAGS="${CPPFLAGS}" CGO_CFLAGS="${CFLAGS}" CGO_CXXFLAGS="${CXXFLAGS}" CGO_LDFLAGS="${LDFLAGS}"
	export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw" GOTOOLCHAIN=local GOWORK=off
	mkdir -p "${GOCACHE}" "$(dirname "${GOENV}")" && : > "${GOENV}"
	export PATH="${GOPATH}/bin:${PATH}"
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_project_dir)/resources/icon.png"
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
build() {
	cd "$(_get_project_dir)" || exit
	_set_go_build_env
	go build -o "${pkgname%-git}" ./cmd/"${pkgname%-git}"
}
package() {
	install -Dm755 "$(_get_project_dir)/${pkgname%-git}" -t "${pkgdir}/usr/bin"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "$(_get_project_dir)/LICENSE"* -t "${pkgdir}/usr/share/licenses/${pkgname}"
}