# Maintainer: NasirA1991 <112448715+NasirA1991@users.noreply.github.com>
pkgname=kwin-scripts-kzones-reforged
pkgver=0.9.6
pkgrel=1
pkgdesc='Snap windows into per-monitor layouts with Snap Assist and Snap Groups for Plasma 6'
arch=('any')
url='https://github.com/NasirA1991/kzones-reforged'
license=('GPL-3.0-only')
depends=('kwin>=6' 'libplasma' 'kirigami' 'qt6-declarative')
_commit=43c9fcbff962b876e5ace782b01b11a56361402d
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('9caaa2751191248e18c4232001a748193dc02fc5de98681c8ea30dc8d21a32e9')

package() {
    cd "kzones-reforged-$_commit"
    local dest="$pkgdir/usr/share/kwin/scripts/kzones-reforged"
    install -Dm644 src/metadata.json "$dest/metadata.json"
    cp -r src/contents "$dest/"
}
