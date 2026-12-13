pkgname=auto-flatpak-run
pkgver=0.0.1
pkgrel=1
pkgdesc="A launcher for flatpak apps that auto updates them"
arch=('any')
license=('GPL3')
depends=('bash' 'flatpak')
source=("afr")
sha256sums=('SKIP')

package() {
    install -Dm755 "$srcdir/afr" "$pkgdir/usr/bin/afr"
}
