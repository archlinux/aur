# Maintainer: aquova <mail at aquova dot net>

pkgname="azaharplus-appimage"
_pkgver=2127.1-A
pkgver="${_pkgver//[.-]/_}"
pkgrel=1
pkgdesc="A fork of the Azahar 3DS emulator that restores some features"
arch=("x86_64")
url="https://github.com/AzaharPlus/AzaharPlus"
license=("GPL2")
provides=("azahar" "azaharplus")
conflicts=("azahar" "azaharplus")
depends=(ffmpeg sdl2)
source=(
    "$url/releases/download/AZAHAR_PLUS_${pkgver}/azaharplus-${_pkgver}-linux.AppImage"
    "azaharplus.desktop"
    "azahar.svg"
)
sha256sums=(
    'd651e7a1b5d788388535bb711764b5ee15f6f9b89016a495d3b7220e6c7dd719'
    'ce8ab3a29aac5244a002793b41f7f45ce940894f42be71c0e47ec50d0e264634'
    'b7941099d70483350c3f1af82bdf55cda68203f12f2e8a9b09b23749de3a5caf'
)
options=("!strip")

package() {
    install -Dm 755 azaharplus-${_pkgver}-linux.AppImage $pkgdir/usr/bin/azahar
    install -Dm 644 $srcdir/azaharplus.desktop -t $pkgdir/usr/share/applications
    install -Dm 644 $srcdir/azahar.svg -t $pkgdir/usr/share/pixmaps
}

