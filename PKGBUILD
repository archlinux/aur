# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Fermín Olaiz <ferminolaiz@gmail.com>

pkgname=aerion-bin
pkgver=0.3.8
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
sha256sums_x86_64=('084ad5d7e084b5ec2101cd37b171cdbbf5b2d6ed143d9c27cf37dd4ed59b77fd')
sha256sums_aarch64=('fb02e41396441d46ecd5351dbb1dfea962386c818f43b5f134ba071ea3318c70')

package() {
    install -Dm755 -t "$pkgdir/usr/bin/" aerion
    install -Dm644 -t "$pkgdir/usr/share/applications/" io.github.hkdb.Aerion.desktop
    install -d "$pkgdir/usr/share/icons/hicolor/"
    cp -a icons/* "$pkgdir/usr/share/icons/hicolor/"
}
