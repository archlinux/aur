# Maintainer: Koolaid <hasoy678 at gmail dot com>

pkgname=metrolist-desktop-bin
pkgver=14.1.0
pkgrel=1
pkgdesc="YouTube Music client for desktop (Stable)"
arch=('x86_64')
url="https://github.com/MetrolistGroup/Metrolist"
license=('GPL-3.0-or-later')
depends=('fuse2')
options=('!strip')
noextract=("metrolist-${pkgver}.AppImage")
source=(
  "metrolist-${pkgver}.AppImage::https://github.com/MetrolistGroup/Metrolist/releases/download/v${pkgver}/metrolist-desktop-linux-x64-${pkgver}.AppImage"
  'metrolist'
  'metrolist.desktop'
  'LICENSE'
  'metrolist.png'
)
sha256sums=(
  '30c86547d7f1ae4aa168455ac9bb51a7d6aecab68ccd702b07a3725ec09af03d'
  '7e3493f95a180616ce9520273676af5849de2c912471e3e24ae8da08b3391c9e'
  '5b140bb332e5d0dceb4f0ed58f5a634e1c7064b7d267d5816f09f7054f2cad68'
  '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986'
  'f0d70d56d2362c5f567ae732ffcd67a7376f7902b79ca2b60f95e08166ffa367'
)

package() {
  install -Dm755 "$srcdir/metrolist-${pkgver}.AppImage" \
    "$pkgdir/opt/${pkgname}/metrolist.AppImage"
  install -Dm755 "$srcdir/metrolist" \
    "$pkgdir/usr/bin/metrolist"
  install -Dm644 "$srcdir/metrolist.desktop" \
    "$pkgdir/usr/share/applications/Metrolist.desktop"
  install -Dm644 "$srcdir/LICENSE" \
    "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "$srcdir/metrolist.png" \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/metrolist.png"
}
