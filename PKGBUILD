# Maintainer: Chien Wong <m@xv97.com>

pkgname=plasma6-applets-ai-usagebar
pkgver=1.56.0
pkgrel=1
pkgdesc="KDE Plasma 6 widget for AI Usage Bar"
arch=('any')
url="https://github.com/akitaonrails/ai-usagebar"
license=('MIT')
depends=("ai-usagebar>=$pkgver" 'kcmutils' 'kirigami' 'libplasma'
         'plasma-workspace' 'plasma5support' 'qt6-declarative')
source=("ai-usagebar-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('df17d5345a9cad27d6acdbe5f96c3c43216dec6fb8eb4c221c6b344fcec8d315')

package() {
    cd "ai-usagebar-$pkgver"
    make install-plasmoid PREFIX=/usr DESTDIR="$pkgdir"
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
