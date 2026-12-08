# Maintainer: Syed Insaf <syedinsaf@proton.me>
pkgname=otaripper-bin
pkgver=3.7.0
pkgrel=1
pkgdesc="Ultra-fast partition extractor for Android OTA files (binary)"
arch=('x86_64')
url="https://github.com/syedinsaf/otaripper"
license=('Apache-2.0')
provides=('otaripper')
conflicts=('otaripper' 'otaripper-git')
source=("otaripper-$pkgver-linux-static-x86_64.tar.gz::$url/releases/download/v$pkgver/otaripper-$pkgver-linux-static-x86_64.tar.gz")
sha256sums=('7704d6f07f33c60016d736665b41ec6742618169cb16221a6b5d10a308eed7ce')

package() {
  install -Dm755 otaripper "$pkgdir/usr/bin/otaripper"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/otaripper/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/otaripper/README.md"
}
