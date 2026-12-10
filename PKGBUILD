# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=cdm-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Browse your registered directories as one merged tree and cd into one (prebuilt)"
arch=('x86_64')
url="https://github.com/qxb3/cdm"
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=('cdm')
conflicts=('cdm' 'cdm-git')
source=("https://github.com/qxb3/cdm/releases/download/v$pkgver/cdm-$pkgver-x86_64.tar.xz")
sha256sums=('cbd71b298b76ccd27ff16f1ac5c6a804378c0adcfc0f819c632fd385a0f7afc8')

package() {
    install -Dm755 cdm "$pkgdir/usr/bin/cdm"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
