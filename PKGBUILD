# Maintainer:  Rod Kay              <rodakay5 at gmail.com>
# Contributor: Sietse van der Molen <sietse@vdmolen.eu>

pkgname=florist
pkgdesc='An open-source implementation of IEEE Standard 1003.5b-1996, the POSIX Ada binding.'
pkgver=2026
pkgrel=3

arch=(x86_64)
url=https://github.com/Blady-Com/florist
license=(GPL-2.0-or-later)

depends=(gcc-ada)
makedepends=(git gprbuild)
options=(staticlibs !strip !lto !debug)   # !lto: keep real code in the static library. !debug: with !strip there's
                                          # no debug package, only empty /usr/src/debug directories.

source=(git+https://github.com/Blady-Com/florist.git#commit=05ac0091de3acdafb86681880dc1b88d478d2a1b
        posix-signals.patch
        posix-implementation.patch
        posix-supplement_to_ada_io.patch
        posix-unsafe_process_primitives.patch
        remove_redundant_parentheses_from-posix-signals.adb.patch)
        
sha256sums=(SKIP
            c8cdc201ce444dd9bcdaf4ed790ce6ce3cfabe922d5e804edc3356cf28b3e1f2
            daefcebb30f49f437562c63b1957891963fbf832448892f4c73ae575735a972c
            0d3366e14e12df13f68c12122eb896cc1be21590f897dda52e212805b529185b
            9750ff2db04afd7d9394101f286206bc0b62085e3bad93de44804a47fad14c72
            fea1b9f91660d13acb96772791b742686dd709a437769c4f06780b289ea37e14)


prepare()
{
  cd $srcdir/$pkgname

  patch -Np0 -i ../posix-signals.patch
  patch -Np0 -i ../posix-implementation.patch
  patch -Np0 -i ../posix-supplement_to_ada_io.patch
  patch -Np0 -i ../posix-unsafe_process_primitives.patch
  patch -Np0 -i ../remove_redundant_parentheses_from-posix-signals.adb.patch
}


build() 
{
  cd $srcdir/$pkgname

  # Pass makepkg's flags to the Ada compiler too (configure already takes CFLAGS and LDFLAGS).
  #
  local _ada_flags="${CFLAGS//-Wformat}"
  _ada_flags="${_ada_flags//-Werror=format-security}"

  ADAFLAGS="$_ada_flags" ./configure --prefix=/usr --with-build-type=Production

  make GPRBUILD="gprbuild -j0"     # The Makefile has no parallelism setting of its own.
  
#  make rm-doc     # Requires gnatdoc, although gnatdoc breaks when building the docs.
}


package() 
{
  cd $srcdir/$pkgname

  make PREFIX="$pkgdir/usr" install     # gprinstall ignores DESTDIR.
  
  ## Add a 'lib_florist' GPR file for Alire compatability.
  #
  cp "$pkgdir"/usr/share/gpr/florist.gpr "$pkgdir"/usr/share/gpr/lib_florist.gpr
  
  sed -i -e 's/\blibrary project Florist\b/library project Lib_Florist/' \
         -e 's/^end Florist;/end Lib_Florist;/'                          \
         "$pkgdir"/usr/share/gpr/lib_florist.gpr
}