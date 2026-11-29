# Maintainer: Max Roder <maxroder@mailbox.org>

pkgname=ddrescuemap
pkgver=0.1.0
pkgrel=1
pkgdesc="Live view of GNU ddrescue rescues: finds running ddrescue processes and shows their mapfile (GTK 4/libadwaita)"
arch=('any')
url="https://github.com/maxir3/ddrescuemap"
license=('GPL-3.0-or-later')
depends=('python' 'python-gobject' 'python-cairo' 'gtk4' 'libadwaita' 'glib2' 'pango'
         'hicolor-icon-theme')
optdepends=('ddrescue: the data recovery tool whose mapfiles are shown')
checkdepends=('desktop-file-utils')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f191d4ab24fcef2415b5691730a344bd3dd738288de0f37d218cd28c8628211e')

check() {
  cd "$pkgname-$pkgver"
  make test lint
}

package() {
  cd "$pkgname-$pkgver"
  make install PREFIX=/usr DESTDIR="$pkgdir"
  find "$pkgdir" -name __pycache__ -prune -exec rm -rf {} +
  python -m compileall -q -d /usr/share/ddrescuemap "$pkgdir/usr/share/ddrescuemap"
}
