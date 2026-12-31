# Maintainer: Syed Insaf <syedinsaf@proton.me>
pkgname=otaripper-bin
pkgver=3.8.1
pkgrel=1
pkgdesc="Ultra-fast partition extractor for Android OTA files (binary)"
arch=('x86_64')
url="https://github.com/syedinsaf/otaripper"
license=('Apache-2.0')
provides=('otaripper')
conflicts=('otaripper' 'otaripper-git')
source=("otaripper-$pkgver-linux-static-x86_64.tar.gz::$url/releases/download/v$pkgver/otaripper-$pkgver-linux-static-x86_64.tar.gz")
sha256sums=('d0c67437af6dbd5c3f2d38ffb17910df0039eb2d07427cc336f3f2274ca7f6a3')

package() {
  install -Dm755 otaripper "$pkgdir/usr/bin/otaripper"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/otaripper/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/otaripper/README.md"
}
