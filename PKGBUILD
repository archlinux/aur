# Maintainer: tsndr <mail@tobias-schneider.io>
pkgname=dbased-bin
_pkgname=dbased
pkgver=0.3.5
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
sha256sums=('3d1a1529c9c00d7bf1973911c538a526fce876f3b7a57e7b5e14163023ef0280')

package() {
    cd "${_pkgname}-${pkgver}-linux-x86_64"
    install -Dm755 dbased "$pkgdir/usr/bin/dbased"
    install -Dm644 data/dev.tsndr.dbased.desktop "$pkgdir/usr/share/applications/dev.tsndr.dbased.desktop"
    install -Dm644 data/dev.tsndr.dbased.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.tsndr.dbased.svg"
    install -Dm644 data/dev.tsndr.dbased.metainfo.xml "$pkgdir/usr/share/metainfo/dev.tsndr.dbased.metainfo.xml"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
