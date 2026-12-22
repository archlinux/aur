# Maintainer:
# Contributor: justanoobcoder <syaorancode@gmail.com>

pkgname=mechvibes
pkgver=3.5.13
pkgrel=1
pkgdesc="A modern mechanical keyboard sound simulator with customizable soundpacks"
arch=('x86_64')
url="https://mechvibes.com/"
license=('MIT')
depends=('alsa-lib'
         'cairo'
         'gdk-pixbuf2'
         'glib2'
         'glibc'
         'gtk3'
         'libgcc'
         'libsoup3'
         'libx11'
         'libxtst'
         'openssl-3'
         'wayland'
         'webkit2gtk-4.1'
         'xdotool'
         'xz'
         'zstd')
makedepends=('cargo')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/hainguyents13/mechvibes/archive/v${pkgver}.tar.gz")
sha256sums=('0b690b06d902a15e949a76839e5386df5657b9d9a00c5de043896192667dae85')

 prepare() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

 build() {
    cd "${pkgname}-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export OPENSSL_NO_VENDOR=1
    export ZSTD_SYS_USE_PKG_CONFIG=1
    export PKG_CONFIG_PATH=/usr/lib/openssl-3/pkgconfig
    CFLAGS+=" -ffat-lto-objects"
    cargo build --frozen --release --all-features
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 "target/release/${pkgname}" -t "${pkgdir}/usr/bin"
    install -d "${pkgdir}/usr/lib/${pkgname}" "${pkgdir}/usr/share/${pkgname}"
    cp -r assets "${pkgdir}/usr/lib/${pkgname}"
    cp -r soundpacks "${pkgdir}/usr/share/${pkgname}"
    install -Dm644 "${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
    install -Dm644 assets/icon.png "${pkgdir}/usr/share/pixmaps/${pkgname}.png"
    install -Dm644 "packaging/linux/${pkgname}.xml" -t "${pkgdir}/usr/share/mime/packages"
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
