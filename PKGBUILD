# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor and Ahthor: qier22 <qier222@outlook.com>
pkgname=yesplaymusic-git
_pkgname=YesPlayMusic
pkgver=3.2.0.r2.g2fcde2f
pkgrel=1
pkgdesc="A better-looking desktop music player for local files, media servers, and plugins.高颜值的桌面音乐播放器，音乐源由插件提供"
arch=(
    'aarch64'
    'x86_64'
)
url="https://yesplaymusic.0xtangerine.com"
_ghurl="https://github.com/qier222/YesPlayMusic"
license=('GPL-3.0-or-later')
provides=("${pkgname%-git}=${pkgver%.r*}")
conflicts=(
    "${pkgname%-git}"
    "my-${pkgname%-git}"
    "${pkgname%-git}-appimage"
    "${pkgname%-git}osd-electron"
    "${pkgname%-git}osd-origin"
    "r3play"
    "r3playx"
)
depends=(
    'glibc'
    'hicolor-icon-theme'
    'mpv'
)
optdepends=(
    'webkitgtk-6.0: 网页登录（插件的 host.webSignIn）需要 WebKitGTK 6.0'
)
makedepends=(
    'go>=1.27.3'
    'git'
)
source=("${pkgname%-git}.git::git+${_ghurl}.git#branch=main")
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
	export CGO_ENABLED=0 GOTOOLCHAIN=local GOWORK=off
	export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
	mkdir -p "${GOCACHE}" "$(dirname "${GOENV}")" && : > "${GOENV}"
	export PATH="${GOPATH}/bin:${PATH}"
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="${_app_dir}/packaging/linux/${pkgname%-git}.png"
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
build() {
	_app_dir="$(_get_project_dir)/mygo"
	cd "${_app_dir}" || return 1
	_set_go_build_env
	go build -ldflags "-s -w -X main.release=1" -o "${pkgname%-git}" .
}
package() {
	_app_dir="$(_get_project_dir)/mygo"
	install -Dm755 "${_app_dir}/${pkgname%-git}" -t "${pkgdir}/usr/bin"
	install -Dm644 "${_app_dir}/packaging/linux/${pkgname%-git}.desktop" -t "${pkgdir}/usr/share/applications"
	_generate_icons
	install -Dm644 "$(_get_project_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}