# Maintainer: blucher <rus.bondarenko2007@gmail.com>
pkgname=kaltvox
pkgver=0.1.1
pkgrel=1
pkgdesc='Fast local desktop music player built with Rust and Tauri'
arch=('x86_64' 'aarch64')
url='https://github.com/BlucherSKK/KaltVox'
license=('GPL-3.0-or-later')
depends=('alsa-lib' 'gcc-libs' 'glibc' 'gtk3' 'hicolor-icon-theme' 'webkit2gtk-4.1')
makedepends=('cargo' 'esbuild' 'pkgconf')
optdepends=('xdg-desktop-portal: native folder chooser dialog')
provides=('kaltvox')
conflicts=('kaltvox-bin')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/BlucherSKK/KaltVox/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('9e35dc1ab89b720fd288f35b68c81a087395bad83c0fc99c87da519bc44e1e68')

prepare() {
    cd "KaltVox-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "KaltVox-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    ./scripts/build-ui.sh
    cargo build --frozen --release
}

package() {
    cd "KaltVox-${pkgver}"
    install -Dm755 "target/release/kaltvox" "${pkgdir}/usr/bin/kaltvox"
    install -Dm644 "assets/kaltvox.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/kaltvox.svg"
    install -Dm644 "assets/kaltvox.desktop" "${pkgdir}/usr/share/applications/kaltvox.desktop"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
