# Maintainer: ethermawe
pkgname=ymusic-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Нативный клиент Яндекс Музыки на Rust и Qt Quick"
arch=('x86_64')
url="https://github.com/ethermawe/ymusic"
license=('GPL-3.0-or-later')
depends=('alsa-lib' 'gcc-libs' 'glibc' 'qt6-base' 'qt6-declarative' 'qt6-svg' 'hicolor-icon-theme')
optdepends=('xdg-utils: открытие страницы входа и папки загрузок')
provides=('ymusic')
conflicts=('ymusic' 'ymusic-git')
options=('!strip' '!debug')
source=("ymusic-${pkgver}-1-x86_64.pkg.tar.zst::https://github.com/ethermawe/ymusic/releases/download/v${pkgver}/ymusic-${pkgver}-1-x86_64.pkg.tar.zst")
sha256sums=('dfa8ac433403aac44f56547a28c681b8126a4b805777b8d328ea9a01c987dd2c')

package() {
    cp -a "$srcdir/usr" "$pkgdir/"
}
