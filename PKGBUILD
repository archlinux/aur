# Maintainer: directrix1
# Contributor: Previous digger AUR maintainers (see the old 'digger' pkgbase)
# Contributor: Daniel J Griffiths <ghost1227@archlinux.us>

# Live-git build of https://github.com/directrix1/digger (Digger Reloaded),
# the maintained fork of sobomax/digger, itself an actively developed fork
# of Andrew Jenner's Digger Remastered. Per the AUR VCS package guidelines
# no commit is needed when upstream merely adds commits; only push when the
# packaging itself changes.

pkgname=digger-git
# Baseline from the last verified build (r<commits>.<hash> of master); the
# pkgver() helper below computes the live value on every build.
pkgver=r644.17a032d
pkgrel=1
pkgdesc="Classic 1983 arcade mining game, remastered fork with SDL2 and SIP network play (git)"
arch=('x86_64')
url="https://github.com/directrix1/digger"
# Upstream is mixed-licensed: GPL-2.0-only, BSD-2-Clause, Beer-Ware and
# public-domain pieces; see debian/copyright and pkg/windows/LICENSE upstream.
license=('GPL-2.0-only' 'BSD-2-Clause' 'Beerware')
depends=('sdl2' 'zlib' 'libx11' 'gcc-libs')
makedepends=('cmake' 'git')
provides=('digger')
conflicts=('digger')
source=('git+https://github.com/directrix1/digger.git'
        'digger.desktop'
        'digger.xpm'
        'LICENSE.Beerware')
sha256sums=('SKIP'
            '9d3b00f997d4f75fb2d09e2ff6cebcd973aaa15e0e58b39c4cd11d8922403692'
            '1bbd907a58734847c097d586ea81544ba05eeb7855bf9e9418930e3017893816'
            'dbe71c58525c8872cbd5c81a224dba47a1751afe5206354969795ee99a81d4e1')

pkgver() {
  cd digger
  # Upstream has no release tags, so use the commits-from-tip form.
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd digger

  cmake -B build \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DDIGGER_WARNINGS_AS_ERRORS=OFF \
    -DDIGGER_INSTRUMENTATION=OFF \
    -DDIGGER_LTO=OFF
  cmake --build build
}

package() {
  cd digger

  DESTDIR="$pkgdir" cmake --install build

  install -Dm644 pkg/windows/LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/GPL-2.0"
  install -Dm644 microsippy/LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/BSD-2-Clause"
  install -Dm644 "$srcdir/LICENSE.Beerware" \
    "$pkgdir/usr/share/licenses/$pkgname/BEERWARE"

  install -Dm644 "$srcdir/digger.desktop" \
    "$pkgdir/usr/share/applications/digger.desktop"
  install -Dm644 "$srcdir/digger.xpm" \
    "$pkgdir/usr/share/icons/digger.xpm"
}
