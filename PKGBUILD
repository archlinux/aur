# Maintainer: Serena Willis <snw@coherent-logic.com>
# For a new release: change pkgver, run updpkgsums, and, for the AUR, makepkg --printsrcinfo > .SRCINFO

pkgname=dtabs
pkgver=0.4.0
pkgrel=1
pkgdesc='Tabbed terminal for CDE, with ReGIS and sixel graphics'
arch=('x86_64')
url='https://freem.coherent-logic.com/'
# the private xterm is under MIT and HPND terms
license=('AGPL-3.0-or-later' 'MIT' 'HPND')
depends=('glibc' 'openmotif' 'libx11' 'libxt' 'libxft' 'libxrandr' 'libxaw' 'libxmu'
         'libxpm' 'libxext' 'libice' 'fontconfig' 'freetype2' 'ncurses' 'libutempter' 'ttf-font'
         'hicolor-icon-theme')
source=("https://freem.coherent-logic.com/downloads/$pkgname-$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('79f24b09339192ff87620d484e5e6db400574cf6f451218ff8eca0c33400558e')

build() {
    cd "$pkgname-$pkgver"
    # Arch has no /usr/libexec
    make XTERMDIR="lib/$pkgname"
}

check() {
    cd "$pkgname-$pkgver"
    # the other tests need podman or a German locale
    build/scale_test
}

package() {
    cd "$pkgname-$pkgver"
    make install DESTDIR="$pkgdir" PREFIX=/usr XTERMDIR="lib/$pkgname"
    install -Dm644 README "$pkgdir/usr/share/doc/$pkgname/README"
    install -Dm644 build/xterm-398/COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING.xterm"
    install -Dm644 packaging/debian/copyright "$pkgdir/usr/share/licenses/$pkgname/copyright"
}
