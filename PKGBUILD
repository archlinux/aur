# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=prettier-ada
pkgdesc='Pretty printer for Ada.'
pkgver=27.0w
pkgrel=3

url=https://github.com/AdaCore/prettier-ada
arch=(x86_64)
license=('Apache-2.0 WITH LLVM-exception')

options=(!lto)   # The static libraries would otherwise ship slim LTO objects, which makepkg strips.
depends=(gcc-ada
         gnatcoll-core
         vss-text)
makedepends=(gprbuild)

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/prettier-ada-src.tar.gz)
sha256sums=(eb4d22ae96746161a29718b18b45fb29f214d69e3726a7e8abfb08d3187c71f2)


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