# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Fermín Olaiz <ferminolaiz@gmail.com>

pkgname=aerion-bin
pkgver=0.3.7
pkgrel=1
pkgdesc="An Open Source Lightweight E-Mail Client"
arch=(x86_64 aarch64)
url="https://aerion.3df.io"
license=(Apache-2.0)
depends=(at-spi2-core cairo gdk-pixbuf2 glib2 glibc gtk3 harfbuzz libsoup3 pango webkit2gtk-4.1 zlib)
provides=(aerion)
conflicts=(aerion)
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::https://github.com/hkdb/aerion/releases/download/v$pkgver/aerion-linux-amd64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::https://github.com/hkdb/aerion/releases/download/v$pkgver/aerion-linux-arm64.tar.gz")
sha256sums_x86_64=('6f8fe2ecfcc41f9a5013b9a10fd3926bbd173117c477bed629593b2d246b5513')
sha256sums_aarch64=('f0a8d7c3ad9ff8400d0bb3046f31b31abfd6a31482943fe9ae573b84a6747ec4')

package() {
    install -Dm755 -t "$pkgdir/usr/bin/" aerion
    install -Dm644 -t "$pkgdir/usr/share/applications/" io.github.hkdb.Aerion.desktop
    install -d "$pkgdir/usr/share/icons/hicolor/"
    cp -a icons/* "$pkgdir/usr/share/icons/hicolor/"
}
