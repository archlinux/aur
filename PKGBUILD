# Maintainer: mengh04 <mengh04@users.noreply.github.com>
pkgname=shotori
pkgver=0.21.0
pkgrel=1
pkgdesc="Wayland-native screenshot tool with annotations, pins, long-capture, and on-device OCR"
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
    'pkgconf'
)
optdepends=(
    'vulkan-driver: GPU rendering backend'
    'xdg-desktop-portal: native Save As file dialog'
)
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/shotori-screenshot/shotori/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d4823d853233101a8b1b67725ebcdc4b6ab72bd92385555bac2601203fca459f')

prepare() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm0755 "target/release/${pkgname}" -t "${pkgdir}/usr/bin/"
    install -Dm0644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    DESTDIR="${pkgdir}" sh scripts/install-desktop.sh /usr
}
