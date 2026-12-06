# Maintainer: Jürg Rechsteiner <>
pkgname=druck-werkzeug
pkgver=1.4.0
pkgrel=2
pkgdesc="Das Druck-Werkzeug ist ein Druck Manager und ein Druck Reparatur Tool"
arch=('x86_64')
url="https://github.com/wergosam/druck-werkzeug"
license=('GPL-3.0-or-later')
depends=('python')
source=("$pkgname-$pkgver.tar.gz::https://github.com/wergosam/druck-werkzeug/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e389baf787d6b7ffa430e4af01c964dbc218aaac0ad4226f2c3132de4b3efc0d')

# TODO: an das jeweilige Projekt anpassen (Build-Schritt bei Bedarf ergänzen,
# Installationspfade korrigieren).
package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "$pkgname.py" "$pkgdir/usr/bin/$pkgname"
}
