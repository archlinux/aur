# Maintainer: Rod Kay <rodakay5 at gnmail.com>

pkgname=sdlada
pkgver=2.5.20
pkgrel=3
pkgdesc="An Ada binding to SDL"

arch=(x86_64)
url=https://github.com/Lucretia/sdlada
license=(Zlib)

depends=(gcc-ada sdl2 sdl2_ttf sdl2_image)
makedepends=(gprbuild)
options=(!lto)   # The static library would otherwise ship slim LTO objects, which makepkg strips.

source=(https://github.com/ada-game-framework/sdlada/archive/refs/tags/v$pkgver.tar.gz)
sha256sums=(7cdf93318bc12df6e02a06e20e52c5efea31a86708e04317c27275ff7118e805)


# Run upstream's makefile with makepkg's flags. 'make install' re-runs gprbuild, so package() needs them too.
#
_make()
{
  local _ada_flags="${CFLAGS//-Wformat}"
  _ada_flags="${_ada_flags//-Werror=format-security}"

  make SDL_PLATFORM=linux SDL_BUILD=static SDL_MODE=release \
       GPRMAKE="gprbuild -cargs:Ada $_ada_flags -cargs:C $CFLAGS -largs $LDFLAGS -gargs" "$@"
}


build()
{
  cd $srcdir/$pkgname-$pkgver
  cd build/gnat

  _make -j1
}


package() 
{
  cd $srcdir/$pkgname-$pkgver
  cd build/gnat

  _make DESTDIR=$pkgdir/usr install

  install -Dm644 $srcdir/$pkgname-$pkgver/LICENCE "$pkgdir/usr/share/licenses/$pkgname/LICENCE"
}