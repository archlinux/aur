# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=markdown
pkgdesc='A markdown parser for Ada.'
pkgver=27.0w
pkgrel=3

url='https://github.com/AdaCore/markdown'
arch=(x86_64)
license=('Apache-2.0 WITH LLVM-exception')
options=(!lto)   # The static libraries would otherwise ship slim LTO objects, which makepkg strips.

depends=(vss-text vss-extra)
makedepends=(gprbuild-toolbox)

_srcdir="${pkgname}-${pkgver}-20260409-168B4-src"

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/markdown-src.tar.gz")
sha256sums=(ae46a445fa83b1b78dd97063e59657e6355326bda8692a2a9c62f6fe37adbb19)


build()
{
    cd "${srcdir}/${_srcdir}"

    # Pass makepkg's flags, without -O2: the Makefile puts ADAFLAGS after the release profile's -O3. There's no
    # shared library, so LDFLAGS isn't needed.
    #
    local _ada_flags="${CFLAGS//-Wformat}"
    _ada_flags="${_ada_flags//-Werror=format-security}"
    _ada_flags="${_ada_flags//-O2}"

    make BUILD_MODE=prod BUILD_PROFILE=release ADAFLAGS="$_ada_flags" all
}


package()
{
    cd "${srcdir}/${_srcdir}"

    make BUILD_MODE=prod \
         BUILD_PROFILE=release \
         DESTDIR="${pkgdir}" \
         install

    install -Dm644 LICENSE.txt \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
