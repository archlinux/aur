# Maintainer: NasirA1991 <112448715+NasirA1991@users.noreply.github.com>
pkgname=kwin-scripts-kzones-reforged
pkgver=0.9.5
pkgrel=1
pkgdesc='Snap windows into per-monitor layouts with Snap Assist and Snap Groups for Plasma 6'
arch=('any')
url='https://github.com/NasirA1991/kzones-reforged'
license=('GPL-3.0-only')
depends=('kwin>=6' 'libplasma' 'kirigami' 'qt6-declarative')
_commit=cad7eabbc1aceec992e5b7b139f8217c27364999
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('7076cce6ddd83448c4f86d5093a6afcdaae2158cd38d18312cd2d875457bcd2c')

# KWin keeps closed dialogs in stackingOrder during their exit animation.
# Asking such a dialog for minSize can crash the compositor on Plasma 6.8.
prepare() {
    cd "kzones-reforged-$_commit"
    local qml=src/contents/ui/main.qml
    sed -i 's/return c && c.normalWindow && !c.internalWindow/return c \&\& !c.deleted \&\& c.normalWindow \&\& !c.internalWindow/' "$qml"
    grep -Fq 'return c && !c.deleted && c.normalWindow && !c.internalWindow' "$qml"
}

package() {
    cd "kzones-reforged-$_commit"
    local dest="$pkgdir/usr/share/kwin/scripts/kzones-reforged"
    install -Dm644 src/metadata.json "$dest/metadata.json"
    cp -r src/contents "$dest/"
}
