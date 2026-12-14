# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=prettier-ada
pkgdesc='Pretty printer for Ada.'
pkgver=27.0w
pkgrel=4

url=https://github.com/AdaCore/prettier-ada
arch=(x86_64)
license=('Apache-2.0 WITH LLVM-exception')

options=(!lto)   # The static libraries would otherwise ship slim LTO objects, which makepkg strips.
depends=(gcc-ada
         gnatcoll-core
         vss-text)
makedepends=(gprbuild)
checkdepends=(python-e3-testsuite)

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/prettier-ada-src.tar.gz
        fix-json-label-and-separator-texts.patch)
sha256sums=(eb4d22ae96746161a29718b18b45fb29f214d69e3726a7e8abfb08d3187c71f2
            7e574da238e0f87ecdde94567584d4258dd22ce65949fd86efddc7d9d40ac87d)


prepare()
{
    cd $srcdir/prettier-ada-27.0w-20260324-166DC-src

    # Backport upstream's fix (ff02f3fa, 2026-10-16): label and alignment table separator texts read from JSON could
    # refer to freed memory, because GNAT moved the function result to the heap without adjusting a short VSS string.
    #
    patch -Np1 -i $srcdir/fix-json-label-and-separator-texts.patch
}


build()
{
    cd $srcdir/prettier-ada-27.0w-20260324-166DC-src

    # Run the Makefile's 'all' loop directly, to pass makepkg's flags. Strip -O2: the flags come after the prod mode's
    # -Ofast.
    #
    local _ada_flags="${CFLAGS//-Wformat}"
    _ada_flags="${_ada_flags//-Werror=format-security}"
    _ada_flags="${_ada_flags//-O2}"

    local _kind
    for _kind in static static-pic relocatable; do
        gprbuild -v -k -XPRETTIER_ADA_LIBRARY_TYPE=$_kind -XLIBRARY_TYPE=$_kind -XPRETTIER_ADA_BUILD_MODE=prod \
                 -P prettier_ada.gpr -p -j0 -cargs $_ada_flags -largs $LDFLAGS -gargs
    done
}


check()
{
    cd $srcdir/prettier-ada-27.0w-20260324-166DC-src

    # Build upstream's test programs against the static library, with the same scenario and flags as build(), so that
    # the library isn't recompiled. The test suite finds the programs on the PATH.
    #
    local _ada_flags="${CFLAGS//-Wformat}"
    _ada_flags="${_ada_flags//-Werror=format-security}"
    _ada_flags="${_ada_flags//-O2}"

    gprbuild -XPRETTIER_ADA_LIBRARY_TYPE=static -XLIBRARY_TYPE=static -XPRETTIER_ADA_BUILD_MODE=prod \
             -P testsuite/test_programs/test_programs.gpr -aP "$PWD" -p -j0 -cargs $_ada_flags -largs $LDFLAGS -gargs

    PATH="$PWD/testsuite/test_programs/bin:$PATH" python testsuite/testsuite.py --show-error-output
}


package()
{
    cd $srcdir/prettier-ada-27.0w-20260324-166DC-src

    PREFIX=$pkgdir/usr \
    make BUILD_MODE=prod install-all

    # Install the license.
    #
    install -D -m644 \
       LICENSE.txt   \
       $pkgdir/usr/share/licenses/$pkgname/LICENSE
}