# Maintainer: TomRhodan <tomrhodan at gmail dot com>
pkgname=penguin-citizen-bin
_pkgname=penguin-citizen
pkgver=0.6.1
pkgrel=1
# Upstream tags are vX.Y.Z or vX.Y.Z-N (e.g. v0.5.4-0). _releasetag holds N, empty for a plain vX.Y.Z tag.
# Independent of pkgrel.
_releasetag=
pkgdesc="A Linux management tool for Star Citizen — RSI Launcher GUI with Wine/Proton runner management"
arch=('x86_64')
url="https://github.com/TomRhodan/penguin-citizen"
license=('GPL-3.0-or-later')
depends=(
    'cairo'
    'desktop-file-utils'
    'gdk-pixbuf2'
    'glib2'
    'gtk3'
    'hicolor-icon-theme'
    'libsoup3'
    'pango'
    'webkit2gtk-4.1'
)
optdepends=(
    'wine: alternative to Proton runners'
    'lutris: optional game launcher integration'
    'gamemode: performance tuning'
    'mangohud: in-game performance overlay'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!emptydirs')
source=("$_pkgname-$pkgver${_releasetag:+-$_releasetag}.deb::$url/releases/download/v${pkgver}${_releasetag:+-$_releasetag}/Penguin.Citizen_${pkgver}_amd64.deb")
sha256sums=('4ddf36bad068310cee9dd9cef10aed78ac0765d9ea4ad9bdf96463a359769637')

package() {
    cd "$srcdir"
    bsdtar -xf data.tar.gz -C "$pkgdir/"
}
