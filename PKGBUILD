# Contributor: Thomas P. <tpxp@live.fr>
# Maintainer: tee < teeaur at duck dot com >
pkgname=tomboy-ng-bin
pkgver=0.43
pkgrel=1
pkgdesc="A complete rewriting of the Tomboy note taking app. QT6 version"
arch=('x86_64')
license=('MIT')
url="https://wiki.gnome.org/Apps/Tomboy"
url='https://wiki.gnome.org/Apps(2f)Tomboy(2f)tomboy(2d)ng.html'
depends=(qt6pas pango libnotify hicolor-icon-theme)
conflicts=("tomboy-ng")
provides=("tomboy-ng")
replaces=("tomboy-ng")
source=(
  "https://github.com/tomboy-notes/tomboy-ng/releases/download/v${pkgver}/tomboy-ng-${pkgver}-1-Qt6-x86_64.pkg.tar.zst"
)
sha256sums=('c49d8d3347b17828165cdbfcd37d64ed4ea29434dc98fef462bbca93986a8775')

package() {
  mv usr "$pkgdir"
#	mkdir -p "$pkgdir/usr/share"
#	for dir in man applications icons locale tomboy-ng; do
#		cp -r "usr/share/$dir" "$pkgdir/usr/share"
#	done

#	install -Dm755 "usr/bin/tomboy-ng" "$pkgdir/usr/bin/tomboy-ng"
}
