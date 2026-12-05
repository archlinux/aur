# Maintainer: Jan Claußen <jan dot claussen10 at web dot de>

pkgname=librtui
pkgver=0.2.2
pkgrel=1
pkgdesc="Radxa TUI library - simple Bash API for whiptail-based TUI applications"
arch=('any')
url="https://github.com/radxa-pkg/librtui"
license=('GPL-3.0-or-later')
depends=('bash' 'libnewt')   # libnewt provides whiptail
makedepends=('git')
source=("git+https://github.com/radxa-pkg/librtui.git#tag=${pkgver}")
sha256sums=('SKIP')

package() {
    cd "$pkgname"
    install -d "$pkgdir/usr"
    cp -r --no-preserve=ownership src/lib src/share "$pkgdir/usr/"
    find "$pkgdir/usr" -name .gitignore -delete
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
