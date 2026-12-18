# Maintainer: tsndr <mail@tobias-schneider.io>
pkgname=dbased-bin
_pkgname=dbased
pkgver=0.3.4
pkgrel=1
pkgdesc="Clean Libadwaita GUI Database Client for MySQL and PostgreSQL (prebuilt binary)"
arch=('x86_64')
url="https://github.com/tsndr/dbased"
license=('MIT')
depends=(
    'gcc-libs'
    'glib2'
    'glibc'
    'gtk4'
    'gtksourceview5'
    'hicolor-icon-theme'
    'libadwaita'
    'pango'
)
provides=('dbased')
conflicts=('dbased')
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-linux-x86_64.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('33f7e00ee4a7911bac4855376a59e7d37bc43715d5d994bec79d840d4263fcd1')

package() {
    cd "${_pkgname}-${pkgver}-linux-x86_64"
    install -Dm755 dbased "$pkgdir/usr/bin/dbased"
    install -Dm644 data/dev.tsndr.dbased.desktop "$pkgdir/usr/share/applications/dev.tsndr.dbased.desktop"
    install -Dm644 data/dev.tsndr.dbased.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.tsndr.dbased.svg"
    install -Dm644 data/dev.tsndr.dbased.metainfo.xml "$pkgdir/usr/share/metainfo/dev.tsndr.dbased.metainfo.xml"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
