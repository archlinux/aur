# Maintainer: Jürg Rechsteiner <>
pkgname=virenscan
pkgver=2.0.0
pkgrel=1
pkgdesc="Umfangreicher Virenscanner auf Basis von clamav."
arch=('x86_64')
url="https://github.com/wergosam/virenscan"
license=('GPL-3.0-or-later')
depends=()
source=("$pkgname-$pkgver.tar.gz::https://github.com/wergosam/virenscan/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('SKIP')

# TODO: an das jeweilige Projekt anpassen (Build-Schritt bei Bedarf ergänzen,
# Installationspfade korrigieren).
package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "$pkgname.py" "$pkgdir/usr/bin/$pkgname"
}
