# Maintainer: Jürg Rechsteiner <>
pkgname=chntpw-gui
pkgver=1.0.8
pkgrel=3
pkgdesc="Eine moderne grafische Benutzeroberfläche für **chntpw** – das bekannte Tool zum Zurücksetzen von Windows-Passwörtern unter Linux."
arch=('x86_64')
url="https://github.com/wergosam/chntpw-gui"
license=('GPL-3.0-or-later')
depends=()
source=("$pkgname-$pkgver.tar.gz::https://github.com/wergosam/chntpw-gui/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('631057ff43e6d851b5939551430a150047b876562f27ba661797c65899991cb5')

# TODO: an das jeweilige Projekt anpassen (Build-Schritt bei Bedarf ergänzen,
# Installationspfade korrigieren).
package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "$pkgname.py" "$pkgdir/usr/bin/$pkgname"
}
