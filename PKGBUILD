# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=cdm-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Browse your registered directories as one merged tree and cd into one (prebuilt)"
arch=('x86_64')
url="https://github.com/qxb3/cdm"
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=('cdm')
conflicts=('cdm' 'cdm-git')
source=("https://github.com/qxb3/cdm/releases/download/v$pkgver/cdm-$pkgver-x86_64.tar.xz")
sha256sums=('6d68b4ef2ec9788f3f74291f647036014cdd7469125ae520ed3d433e91b5d797')

package() {
    install -Dm755 cdm "$pkgdir/usr/bin/cdm"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
