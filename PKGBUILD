# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=cdm-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Browse your registered directories as one merged tree and cd into one (prebuilt)"
arch=('x86_64')
url="https://github.com/qxb3/cdm"
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=('cdm')
conflicts=('cdm' 'cdm-git')
source=("https://github.com/qxb3/cdm/releases/download/v$pkgver/cdm-$pkgver-x86_64.tar.xz")
sha256sums=('24cc39e6323722f9140e4e3de28a8219b36444d8d92547dc61569c300a099cd6')

package() {
    install -Dm755 cdm "$pkgdir/usr/bin/cdm"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
