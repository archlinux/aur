# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=gnatstudio-bin
pkgver=2026.2
pkgrel=5
epoch=1
pkgdesc='GNAT Programming Studio for Ada binary'

arch=(x86_64)
url='https://github.com/AdaCore/gnatstudio'
license=(GPL-3.0-or-later)

depends=(python
         libx11            # The bundled GTK and Cairo libraries link to these system X11 libraries.
         libxcb
         libxcomposite
         libxcursor
         libxdamage
         libxext
         libxfixes
         libxi
         libxinerama
         libxrandr)
optdepends=('libxcrypt-compat: for printing via CUPS')
makedepends=(adwaita-icon-theme-legacy)   # package() copies some of its icons into the bundle.
conflicts=(gnatstudio
           gnatstudio-appimage)

options=(!strip)

_srcdir="gnatstudio-2026.2-20260409-x86_64-linux-bin"

source=(https://github.com/AdaCore/gnatstudio/releases/download/gnatstudio-2026.2-20260409/$_srcdir.tar.gz
        COPYING3)

sha256sums=(4017aa6698253732dbb611d1f784846a3fd508ae74bd0979b5e50f0207402fb7
            8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903)


package() {
    cd "$srcdir/$_srcdir"

    ./doinstall "$pkgdir/opt/gnatstudio"

    # 'doinstall' generates the GTK input method modules cache with '$pkgdir' in its paths. Remove it.
    #
    sed -i "s|$pkgdir||g" "$pkgdir/opt/gnatstudio/lib/gnatstudio/gtk-3.0/3.0.0/immodules.cache"


    # Install missing AdwaitaLegacy icons.
    #
    local _icon_base="$pkgdir/opt/gnatstudio/share/icons/AdwaitaLegacy"
    local _sizes=(16x16 22x22 24x24 32x32 48x48)
    local _categories=(legacy status)

    for _size in "${_sizes[@]}"; do
        for _cat in "${_categories[@]}"; do
            install -Dm644 \
                "/usr/share/icons/AdwaitaLegacy/$_size/$_cat/image-missing.png" \
                "$_icon_base/$_size/$_cat/image-missing.png"
        done
    done


    # Regenerate the GDK loaders pixbuf cache, with the bundled tool, from the loaders in '$pkgdir'. Then remove
    # '$pkgdir' from the loader paths.
    #
    local _pixbuf=/opt/gnatstudio/lib/gnatstudio/gdk-pixbuf-2.0/2.10.0

    GDK_PIXBUF_MODULEDIR="$pkgdir$_pixbuf/loaders" \
    LD_LIBRARY_PATH="$pkgdir/opt/gnatstudio/lib/gnatstudio${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" \
    "$pkgdir/opt/gnatstudio/bin/gdk-pixbuf-query-loaders" \
        | sed "s|$pkgdir||g" > "$pkgdir$_pixbuf/loaders.cache"
    

    # Install the license.
    #
    install -Dm644 "$srcdir/COPYING3" \
        "$pkgdir/usr/share/licenses/$pkgname/COPYING3"
}
