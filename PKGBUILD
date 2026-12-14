# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=adasat
pkgdesc='Implementation of a DPLL-based SAT solver in Ada.'
pkgver=27.0w
pkgrel=3

url=https://github.com/AdaCore/AdaSAT
arch=(x86_64)
license=('Apache-2.0 WITH LLVM-exception')

depends=(gcc-ada)
makedepends=(gprbuild)
checkdepends=(python-e3-testsuite)

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/adasat-src.tar.gz)
sha256sums=(f9576c214c980680dc4ef13375b464679679e0de5e3d9770b8e0c2f32d84576f)


prepare()
{
    cd $srcdir/adasat-27.0w-20260324-1629D-src

    # Upstream's 'prod' mode compiles with '-flto'. Make the objects 'fat', so the static libraries keep real code
    # after makepkg strips the LTO sections from them.
    #
    sed -i 's/"-flto")/"-flto", "-ffat-lto-objects")/' adasat.gpr
}


build()
{
    cd $srcdir/adasat-27.0w-20260324-1629D-src

    # Build each library kind, as 'make all-libs' does, but pass makepkg's flags. Drop their -O2, so that
    # upstream's -Ofast still applies.
    #
    local _ada_flags="${CFLAGS//-Wformat}"
    _ada_flags="${_ada_flags//-Werror=format-security}"
    _ada_flags="${_ada_flags//-O2}"

    local _kind
    for _kind in static static-pic relocatable; do
        gprbuild -P adasat.gpr -p -j0 --relocate-build-tree=. -XLIBRARY_TYPE=$_kind -XBUILD_MODE=prod \
                 -cargs $_ada_flags -largs $LDFLAGS -gargs
    done
}


check()
{
    cd $srcdir/adasat-27.0w-20260324-1629D-src

    # Each test builds a program that 'with's adasat, without build()'s flags. Run them against a temporary install,
    # so that they can't recompile the library in the build tree.
    #
    rm -rf "$srcdir/check-prefix"
    BUILD_MODE=prod INSTALL_DIR="$srcdir/check-prefix/usr" make install

    GPR_PROJECT_PATH="$srcdir/check-prefix/usr/share/gpr" LIBRARY_TYPE=static \
    python testsuite/testsuite.py --show-error-output
}


package()
{
    cd $srcdir/adasat-27.0w-20260324-1629D-src

    BUILD_MODE=prod         \
    INSTALL_DIR=$pkgdir/usr \
    make install 

    # Install the license.
    #
    install -D -m644 \
       LICENSE       \
       $pkgdir/usr/share/licenses/$pkgname/LICENSE
}