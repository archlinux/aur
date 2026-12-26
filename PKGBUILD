# Maintainer: Nero Blackstone <gf7600gs@gmail.com>
# Co-Maintainer: Skooma Bwoy <skooma.bwoy@keemail.me>

pkgname=numaplayer
pkgver=3.0.2
pkgrel=1
pkgdesc="Studiologic Numa Player: standalone and vst3 plugin"
arch=('x86_64')
url="https://www.studiologic-music.com/products/numaplayer"
license=('custom:proprietary')
depends=('alsa-lib' 'fontconfig' 'freetype2' 'curl' 'gcc-libs')
# The download needs a free Studiologic account. Download the Linux .deb from
# https://www.studiologic-music.com/products/numaplayer
# and save it next to this PKGBUILD as NumaPlayer_<pkgver>.deb
source=("file://NumaPlayer_${pkgver}.deb")
sha256sums=('9f049f137b0ba1df0c2ffeef1df71482beeea9c89ca4096213683992639c8d92')
options=('!strip')

prepare() {
    cd "$srcdir"
    bsdtar -xf data.tar.*
}

package() {
    cd "$srcdir"
    # installing binary
    install -Dm755 "usr/bin/Numa Player" "$pkgdir/usr/bin/Numa Player"
    # installing vst3
    install -dm755 "$pkgdir/usr/lib/vst3"
    cp -r "usr/lib/vst3/Numa Player.vst3" "$pkgdir/usr/lib/vst3/"
    # adding desktop entry
    install -Dm644 "usr/share/applications/Numa Player.desktop" \
        "$pkgdir/usr/share/applications/Numa Player.desktop"
    # adding icon
    install -Dm644 "usr/share/icons/hicolor/256x256/apps/NumaPlayer.png" \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/NumaPlayer.png"
}
