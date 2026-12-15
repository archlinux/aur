# Maintainer: Chien Wong <m@xv97.com>

pkgname=plasma6-applets-ai-usagebar
pkgver=1.59.0
pkgrel=1
pkgdesc="KDE Plasma 6 widget for AI Usage Bar"
arch=('any')
url="https://github.com/akitaonrails/ai-usagebar"
license=('MIT')
depends=("ai-usagebar>=$pkgver" 'kcmutils' 'kirigami' 'libplasma'
         'plasma-workspace' 'plasma5support' 'qt6-declarative')
source=("ai-usagebar-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('bc09060058ce3b39c5684fdc40cd712da9879e14fec2176999eae173fd6dca18')

package() {
    cd "ai-usagebar-$pkgver"
    make install-plasmoid PREFIX=/usr DESTDIR="$pkgdir"
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
