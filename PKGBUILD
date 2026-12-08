# Maintainer: Rod Kay <rodakay5 at gmail dot com>

pkgname=gnatstudio-bin
pkgver=2026.2
pkgrel=6
epoch=1
pkgdesc='GNAT Programming Studio for Ada binary'

arch=(x86_64 aarch64)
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

options=(!strip !debug)

_release="gnatstudio-2026.2-20260409"
_srcdir="$_release-$CARCH-linux-bin"

source=(COPYING3
        gnatstudio.desktop)
source_x86_64=(https://github.com/AdaCore/gnatstudio/releases/download/$_release/$_release-x86_64-linux-bin.tar.gz)
source_aarch64=(https://github.com/AdaCore/gnatstudio/releases/download/$_release/$_release-aarch64-linux-bin.tar.gz)

sha256sums=(8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903
            b8897f74e1c518072b66e35b021a03778e29b0a4c1d7e2807a30d9083e0e4a8f)
sha256sums_x86_64=(4017aa6698253732dbb611d1f784846a3fd508ae74bd0979b5e50f0207402fb7)
sha256sums_aarch64=(5877bbe6eed939eed7a9bdebabbbcbb50dc8c279922f9558902fe2812446e00b)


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
    

    # Install launchers in '/usr/bin'. The bundle's 'gnatstudio' script finds the bundle from its own path, so it
    # can't be symlinked.
    #
    local _prog

    for _prog in gnatstudio gnatstudio_cli; do
        install -Dm755 /dev/stdin "$pkgdir/usr/bin/$_prog" <<EOF
#!/bin/sh
exec /opt/gnatstudio/bin/$_prog "\$@"
EOF
    done


    # Install the desktop entry and its icon. The bundle's logo is 58x64, despite its '32x32' directory, so it goes
    # in pixmaps rather than a fixed-size icon theme directory.
    #
    install -Dm644 "$srcdir/gnatstudio.desktop" \
        "$pkgdir/usr/share/applications/gnatstudio.desktop"

    install -Dm644 "$pkgdir/opt/gnatstudio/share/gnatstudio/icons/hicolor/32x32/apps/gnatstudio_logo.png" \
        "$pkgdir/usr/share/pixmaps/gnatstudio.png"


    # Install the license.
    #
    install -Dm644 "$srcdir/COPYING3" \
        "$pkgdir/usr/share/licenses/$pkgname/COPYING3"
}
