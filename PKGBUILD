# Maintainer: Syed Insaf <syedinsaf@proton.me>
pkgname=otaripper-bin
pkgver=3.6.0
pkgrel=1
pkgdesc="Ultra-fast partition extractor for Android OTA files (binary)"
arch=('x86_64')
url="https://github.com/syedinsaf/otaripper"
license=('Apache-2.0')
provides=('otaripper')
conflicts=('otaripper' 'otaripper-git')
source=("otaripper-$pkgver-linux-static-x86_64.tar.gz::$url/releases/download/v$pkgver/otaripper-$pkgver-linux-static-x86_64.tar.gz")
sha256sums=('f7620c791b06b96f67d6b7805fe27e390d6f87eccd6a0949a25e33363daef11b')

package() {
  install -Dm755 otaripper "$pkgdir/usr/bin/otaripper"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/otaripper/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/otaripper/README.md"
}
