# Maintainer: bodhi.zazen
pkgname=fortune-mod-origin
pkgver=1.0.3
pkgrel=1
pkgdesc="Cosmological, philosophical, scientific, and literary dimensions of existence for fortune-mod"
arch=('any')
url="https://gitlab.com/bodhi.zazen/origin"
license=('GPL-3.0-or-later')
depends=('fortune-mod' 'python' 'tk')
optdepends=(
    'zenity: alternative plain-text dialog frontend'
)
source=("$pkgname-$pkgver.tar.gz::$url/-/archive/v$pkgver/origin-v$pkgver.tar.gz")
sha256sums=('7f9c506253316b5d6bf9ab573338a512b9c6cc2ce1361423d8214f178f4e2bb1')

package() {
    cd "$srcdir/origin-v$pkgver"

    install -Dm755 contingency "$pkgdir/usr/bin/contingency"
    install -Dm755 contingency-zenity "$pkgdir/usr/bin/contingency-zenity"

    install -Dm644 origin "$pkgdir/usr/share/fortune/origin"
    install -Dm644 origin.dat "$pkgdir/usr/share/fortune/origin.dat"

    sed 's|Exec=.*|Exec=/usr/bin/contingency -g|' \
        origin.desktop >| origin.desktop.pkg
    install -Dm644 origin.desktop.pkg "$pkgdir/usr/share/applications/origin.desktop"
    install -Dm644 origin.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/origin.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
