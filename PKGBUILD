# Maintainer: Serena Willis <snw@coherent-logic.com>
# For a new release: change pkgver, run updpkgsums, and, for the AUR, makepkg --printsrcinfo > .SRCINFO

pkgname=dtabs
pkgver=0.3.0
pkgrel=1
pkgdesc='Tabbed terminal for CDE, with ReGIS and sixel graphics'
arch=('x86_64')
url='https://freem.coherent-logic.com/'
# the private xterm is under MIT and HPND terms
license=('AGPL-3.0-or-later' 'MIT' 'HPND')
depends=('glibc' 'openmotif' 'libx11' 'libxt' 'libxft' 'libxrandr' 'libxaw' 'libxmu'
         'libxpm' 'libxext' 'libice' 'fontconfig' 'freetype2' 'ncurses' 'libutempter' 'ttf-font')
source=("https://freem.coherent-logic.com/downloads/$pkgname-$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('853f9de74d8a088bf13503ac275bd5364bbb62135a367d99c4e53abc177d3a7f')

prepare() {
    cd "$pkgname-$pkgver"
    # Arch has no /usr/libexec
    grep -q '"/libexec/"' src/term.c
    sed -i 's,"/libexec/","/lib/",' src/term.c
    # xterm calls libfreetype itself, and libXft no longer brings it in
    grep -q '^\./configure ' xterm/build
    sed -i 's,^\./configure ,LIBS=-lfreetype &,' xterm/build
}

build() {
    cd "$pkgname-$pkgver"
    make
}

check() {
    cd "$pkgname-$pkgver"
    # the other tests need podman or a German locale
    build/scale_test
}

package() {
    cd "$pkgname-$pkgver"
    make install DESTDIR="$pkgdir" PREFIX=/usr LIBEXEC="/usr/lib/$pkgname"
    install -Dm644 README "$pkgdir/usr/share/doc/$pkgname/README"
    install -Dm644 build/xterm-398/COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING.xterm"
    install -Dm644 packaging/debian/copyright "$pkgdir/usr/share/licenses/$pkgname/copyright"
}
