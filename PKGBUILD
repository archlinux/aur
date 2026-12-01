# Maintainer: Chien Wong <m@xv97.com>

pkgname=plasma6-applets-ai-usagebar
pkgver=1.55.2
pkgrel=1
pkgdesc="KDE Plasma 6 widget for AI Usage Bar"
arch=('any')
url="https://github.com/akitaonrails/ai-usagebar"
license=('MIT')
depends=("ai-usagebar>=$pkgver" 'kcmutils' 'kirigami' 'libplasma'
         'plasma-workspace' 'plasma5support' 'qt6-declarative')
source=("ai-usagebar-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('69a47b4d624028e2c1df5e1ec3ce52b075caacb8e1b98760151327c4bfd3656c')

package() {
    cd "ai-usagebar-$pkgver"
    make install-plasmoid PREFIX=/usr DESTDIR="$pkgdir"
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
