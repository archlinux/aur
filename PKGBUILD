# Maintainer: TJ Theesfeld <william@theesfeld.net>

pkgname=scratchbuf
pkgver=1.2.0
pkgrel=1
_ios_core_ver=2.2.0
pkgdesc="Persistent Emacs *scratch* buffer for Linux (GTK4/libadwaita + Unix CLI) with inline math, optional Emacs injection & zero-server P2P sync"
arch=('x86_64' 'aarch64')
url="https://theesfeld.net"
license=('LicenseRef-MITNC-1.0')
depends=('gtk4' 'libadwaita' 'glib2' 'avahi' 'hicolor-icon-theme')
optdepends=(
    'gtk4-layer-shell: native taskbar dropdown anchoring on wlroots Wayland compositors (Hyprland, Sway, COSMIC)'
    'bluez: opt-in Bluetooth LE L2CAP proximity sync'
    'emacs: opt-in live injection into the Emacs *scratch* buffer'
)
makedepends=('cmake' 'pkgconf' 'rust' 'cargo' 'groff')
provides=('scratchbuf')
conflicts=('scratchbuf-git')
source=(
    "${pkgname}-${pkgver}.tar.gz::https://github.com/theesfeld/scratchbuf-linux/archive/refs/tags/v${pkgver}.tar.gz"
    "scratchbuf-core-${_ios_core_ver}.tar.gz::https://github.com/theesfeld/scratchbuf-ios/archive/refs/tags/v${_ios_core_ver}.tar.gz"
)
sha256sums=(
    'e6ffd45fb680ca4ea899e70425cd14746ec931840b81702dfc6f1b6c8dde617c'
    '3b034f8faded8b9bace784ade9156df9b27b7f9365555c82ff2d429e6d505157'
)

build() {
    export CARGO_HOME="${srcdir}/cargo"
    unset CARGO_TARGET_DIR

    cmake -B build -S "scratchbuf-linux-${pkgver}" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DSCRATCHBUF_CORE_DIR="${srcdir}/scratchbuf-ios-${_ios_core_ver}/Core" \
        -Wno-dev
    cmake --build build --parallel
}

check() {
    ctest --test-dir build --output-on-failure
    groff -ww -z -man "scratchbuf-linux-${pkgver}/docs/scratch.1"
}

package() {
    DESTDIR="${pkgdir}" cmake --install build
    install -Dm644 "scratchbuf-linux-${pkgver}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
