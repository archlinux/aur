# Maintainer: Rod Kay  <charlie5 on #ada at irc.libera.chat>

pkgname=adacurses
pkgver=20261205
pkgrel=3
epoch=1
pkgdesc='An Ada binding to the ncurses C library.'

arch=(x86_64)
url='https://invisible-island.net/ncurses/ncurses-Ada95.html'
license=(MIT)
options=(!lto)

depends=(bash gcc-ada ncurses)
makedepends=(gcc-ada gprbuild)

source=(https://invisible-mirror.net/archives/AdaCurses/current/AdaCurses-$pkgver.tgz
        adacurses.gpr.in)

sha256sums=('02d3a560c6df81ffd5fa3d3e3887c156e603c5e6dccad80f01f4a7cd084d743f'
            '3d722aac3df43e5baad8ee1054de86a4d3c41b234efdff97ae2bac0ee22e3b4a')

_prefix=/usr


# makepkg's flags, for Ada. GCC's -Wformat options are for C only.
#
_ada_flags()
{
   local _flags="${CFLAGS//-Wformat}"
   echo "${_flags//-Werror=format-security}"
}


prepare()
{
   cd $srcdir/AdaCurses-$pkgver

   sed -e '/(INSTALL_PROG)/d'    \
       -e 's/@ADAGEN_LDFLAGS@//' \
       -i gen/Makefile.in

   # Add a make variable for makepkg's flags to the library's gprbuild command and to the samples' Ada flags. They
   # can't go in configure's ADAFLAGS: configure passes those to 'gnatmake -P', which rejects compiler switches, and
   # would then build the library without its .ali files.
   #
   sed -i '/^@USE_GNAT_GPRBUILD@\tgprbuild /s/$/ -cargs:Ada $(MAKEPKG_ADAFLAGS)/' src/Makefile.in
   sed -i 's/^ADAFLAGS\t= @ADAFLAGS@/& $(MAKEPKG_ADAFLAGS)/'                    samples/Makefile.in
}


build()
{
   cd $srcdir/AdaCurses-$pkgver

   ./configure --prefix=$_prefix                                 \
               --with-ada-include=$_prefix/include/adacurses     \
               --with-ada-objects=$_prefix/lib/adacurses         \
               --libdir=$_prefix/lib/adacurses                   \
               --enable-widec

   make -j1 MAKEPKG_ADAFLAGS="$(_ada_flags)"     # configure gives C code CFLAGS itself.
}


package()
{
   cd $srcdir/AdaCurses-$pkgver

   make DESTDIR="$pkgdir" MAKEPKG_ADAFLAGS="$(_ada_flags)" install

   # adacurses-config sets DESTDIR, to the install prefix given to configure, in a line it doesn't use. Without that
   # prefix, the line is left as ': "${}"', which bash rejects.
   #
   sed -i '/^: "\${[^}]*}"$/d' "$pkgdir/usr/bin/adacurses-config"

   mkdir -p $pkgdir$_prefix/share/gpr

   sed "s|@PREFIX@|$_prefix|g"  \
      $srcdir/adacurses.gpr.in  \
      > $pkgdir$_prefix/share/gpr/adacurses.gpr

   make -C doc DESTDIR="$pkgdir" install.html

   # Install the license.
   #
   install -D -m644 \
      COPYING       \
      $pkgdir/usr/share/licenses/$pkgname/COPYING
}
