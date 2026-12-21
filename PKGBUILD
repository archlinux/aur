# Maintainer: Naro-Xeno <https://github.com/naroxeno>

pkgname=cuprum-bin
pkgver=0.2.0pre.2
_upstream_ver=${pkgver/pre/-pre}
pkgrel=1
pkgdesc='Mod manager and Steam launcher for Casualties: Unknown'
arch=('x86_64')
url='https://github.com/Cuprum-Unknown/Cuprum'
license=('AGPL-3.0-or-later' 'OFL-1.1')
depends=('cairo' 'fontconfig' 'glib2' 'glibc>=2.43' 'graphene' 'gtk4>=4.14'
         'harfbuzz' 'libgcc' 'pango' 'xdg-utils')
optdepends=('steam: launch the game through Steam')
provides=("cuprum=$pkgver")
conflicts=('cuprum')
options=('!strip' '!debug')
source=("cuprum-$_upstream_ver.tar.gz::$url/releases/download/v$_upstream_ver/Cuprum.tar.gz"
        'fusion-pixel-2026.11.10-OFL::https://raw.githubusercontent.com/TakWolf/fusion-pixel-font/2026.11.10/LICENSE-OFL')
sha256sums=('3f04a79b1d5edf475d67c967b4b54f71128ecea6452eeaadeb812a96b3425e52'
            'bc518cf64b8032c07690f33cc270c35c179255a6ac8efa7c165ebae7e8f76a63')

package() {
    local id=com.naroxeno.cuprum
    cd Cuprum

    # NSH locates its assets relative to the resolved executable.
    install -Dm755 Cuprum "$pkgdir/usr/lib/cuprum/Cuprum"
    cp -r nsh "$pkgdir/usr/lib/cuprum/"
    install -d "$pkgdir/usr/bin"
    ln -s ../lib/cuprum/Cuprum "$pkgdir/usr/bin/cuprum"

    install -Dm644 "$id.png" -t "$pkgdir/usr/share/icons/hicolor/256x256/apps"
    install -Dm644 "$id.desktop" -t "$pkgdir/usr/share/applications"
    sed -i 's/^Exec=Cuprum$/Exec=cuprum/' "$pkgdir/usr/share/applications/$id.desktop"
    install -Dm644 "$id.metainfo.xml" -t "$pkgdir/usr/share/metainfo"
    sed -i -e "s|<summary>Cuprum</summary>|<summary>$pkgdesc</summary>|" \
        -e "/<metadata_license>/a\  <url type=\"homepage\">$url</url>" \
        "$pkgdir/usr/share/metainfo/$id.metainfo.xml"
    install -Dm644 "$srcdir/fusion-pixel-2026.11.10-OFL" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-OFL"
}
