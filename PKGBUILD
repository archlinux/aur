# Maintainer: Phusit Somboonyingsuk <lazykern@gmail.com>

pkgname=mprisence-desktop-bin
_pkgname=${pkgname%-bin}
pkgver=v1.12.2
pkgrel=1
pkgdesc="Desktop window and system tray for mprisence"
arch=("x86_64")
url="https://github.com/lazykern/mprisence"
license=("MIT")
depends=("mprisence>=1.12.0" "dbus" "libgcc" "hicolor-icon-theme" "fontconfig" "libglvnd"
         "wayland" "libxkbcommon" "libxkbcommon-x11" "libx11" "libxcb" "libxcursor"
         "libxi" "xdg-utils")
provides=("mprisence-desktop=${pkgver#v}")
conflicts=("mprisence-desktop")
options=('!debug')
_filename="$_pkgname-$pkgver-$CARCH-unknown-linux-gnu.tar.gz"
source=("$url/releases/download/$pkgver/$_filename")
sha256sums=('df2ed7efa80e7c2e935fdc083a5457a31052043b20b5951f15d38f46dc32b80d')

package() {
    cd "$srcdir"
    local app_id=io.github.lazykern.mprisence
    install -Dm755 "mprisence-desktop" "$pkgdir/usr/bin/mprisence-desktop"
    install -Dm644 "$app_id.desktop" "$pkgdir/usr/share/applications/$app_id.desktop"
    install -Dm644 "$app_id.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$app_id.svg"
    install -Dm644 "$app_id.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/$app_id.png"
    install -Dm644 "$app_id.metainfo.xml" "$pkgdir/usr/share/metainfo/$app_id.metainfo.xml"
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
