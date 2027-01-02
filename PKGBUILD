# Maintainer: mengh04 <mengh04@users.noreply.github.com>
pkgname=shotori-git
_pkgname=shotori
pkgver=0.23.1.r0.g46489ae
pkgrel=1
pkgdesc="Wayland-native screenshot tool with annotations, pins, long-capture, and on-device OCR (git)"
arch=('x86_64' 'aarch64')
url="https://shotori.mengh04.top"
license=('MIT')
depends=(
    'gtk4>=4.14'
    'gtk4-layer-shell'
    'gcc-libs'
    'glibc'
    'hicolor-icon-theme'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
    'vulkan-icd-loader'
    'wayland'
)
makedepends=(
    'cargo'
    'fontconfig'
    'freetype2'
    'git'
    'pkgconf'
)
optdepends=(
    'vulkan-driver: GPU rendering backend'
    'xdg-desktop-portal: native Save As dialog and portal recording'
    'ffmpeg: export a recording as GIF'
    'gstreamer: portal recording pipeline tools'
    'gst-plugin-pipewire: portal recording source'
    'gst-plugin-va: portal recording with a VA hardware encoder'
    'gst-plugins-base-libs: portal recording video rate and audio conversion'
    'gst-plugins-good: portal recording MP4 muxer and PulseAudio input'
    'gst-plugins-bad: portal recording codec parsers and FDK AAC audio'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!lto')
source=("${_pkgname}::git+https://github.com/shotori-screenshot/shotori.git")
sha256sums=('SKIP')

pkgver() {
    cd "${_pkgname}"
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    cd "${_pkgname}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${_pkgname}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

package() {
    cd "${_pkgname}"
    install -Dm0755 "target/release/${_pkgname}" -t "${pkgdir}/usr/bin/"
    install -Dm0644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    DESTDIR="${pkgdir}" sh scripts/install-desktop.sh /usr
}
