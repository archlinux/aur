# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=gtkada
pkgdesc='Ada bindings for the Gtk+ library.'
pkgver=27.0w
pkgrel=3
epoch=1

url='https://github.com/AdaCore/gtkada'
arch=(x86_64)
license=('GPL-3.0-or-later WITH GCC-exception-3.1')
options=(!lto)

depends=(gcc-ada
         gtk3)
makedepends=(gprbuild-toolbox
             python-sphinx
             python-sphinx_rtd_theme
             texlive-meta)

_gtkada_src=gtkada-27.0w-20260409-163D3-src

source=(https://github.com/charlie5/archlinux-gnatstudio-support/raw/refs/heads/main/gnatstudio-sources-2026/gtkada-src.tar.gz
        Makefile.in-patch)
sha256sums=(217ca366be4dc581b3b04e942d8b36e29e41561fa9e8d1b03cd2e9adb85e52ab
            f525df1f7c319f1dc95ddafe1a73d961ce162c6171c97b0df3ae756122ca76d4)


prepare()
{
    cd "${srcdir}/${_gtkada_src}"

    patch -Np1 -i ../Makefile.in-patch
}


build()
{
    cd "${srcdir}/${_gtkada_src}"

    ./configure --prefix=/usr

    ## Strip flags incompatible with GNAT.
    #
    local _ada_flags="${CFLAGS//-Wformat}"
    _ada_flags="${_ada_flags//-Werror=format-security}"

    # Disable RPATH usage with -R.
    # Only use a single job (-j1) to prevent the same file being compiled simultaneously
    # which results in build artifacts being overwritten.
    #
    make -j1 GPRBUILD_SWITCHES="-R -cargs ${_ada_flags} -largs ${LDFLAGS} -gargs"


    ## Make the user's guide. Not the reference manual: gnatdoc shows GtkAda's doc markup in it as literal text.
    #
    make -C docs/gtkada_ug html latexpdf > make_docs.log
}


package()
{
    cd "${srcdir}/${_gtkada_src}"

    make -j1 DESTDIR="${pkgdir}" install

    ## Move the GNAT Studio help menu plug-in from share/gps, which GNAT Studio no longer reads, to where it looks,
    #  and drop its entry for the reference manual, which isn't built.
    #
    install -Dm644 -t "${pkgdir}/usr/share/gnatstudio/plug-ins" "${pkgdir}/usr/share/gps/plug-ins/gtkada.xml"
    sed -i '/<documentation_file>/{N;/gtkada_rm/{:a;N;/<\/documentation_file>/!ba;d}}' \
        "${pkgdir}/usr/share/gnatstudio/plug-ins/gtkada.xml"
    rm -r "${pkgdir}/usr/share/gps"


    ## Install the license.
    #
    install -Dm644 COPYING3 \
        "${pkgdir}/usr/share/licenses/${pkgname}/COPYING3"


    ## Install the custom license.
    #
    install -Dm644 COPYING.RUNTIME \
        "${pkgdir}/usr/share/licenses/${pkgname}/COPYING.RUNTIME"
}
