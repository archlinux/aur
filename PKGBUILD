# Maintainer: Sergio Conde <skgsergio at gmail dot com>

pkgname=quickbuds-bin
pkgver=6.5.1
pkgrel=1
pkgdesc="Control OnePlus, OPPO and realme earbuds"
arch=('x86_64')
url="https://github.com/spizganed/QuickBuds"
license=('GPL-3.0-or-later')
# Only what the package itself uses and does not bring along.
depends=(
  # Libraries that files in the AppImage link to
  'e2fsprogs' 'expat' 'fontconfig' 'freetype2' 'fribidi' 'glibc' 'gmp' 'harfbuzz'
  'libdrm' 'libgcc' 'libglvnd' 'libgpg-error' 'libstdc++' 'libx11' 'libxcb' 'mesa'
  'wayland' 'zlib'
  # Programs that the app and its start scripts run
  'bash' 'coreutils' 'curl' 'dbus' 'xdg-utils'
  # The Bluetooth service, and the folder of the icon
  'bluez' 'hicolor-icon-theme'
)
optdepends=(
  'bluez-utils: pair earbuds with bluetoothctl'
  'gnome-shell-extension-appindicator: tray icon on GNOME'
)
provides=("quickbuds=$pkgver")
conflicts=('quickbuds')
# Keep the upstream binaries as released.
options=('!strip' '!debug')
source=("$pkgname-$pkgver.AppImage::$url/releases/download/v$pkgver/QuickBuds-linux-x64.AppImage"
        'quickbuds.desktop'
        'quickbuds.sh')
noextract=("$pkgname-$pkgver.AppImage")
sha256sums=('94e0eb060eb1e928ea9b62a14497cf5d79289e0c7d14f209a578981efb93e977'
            'c065211db030fd71da97b54b0187acb60fd4dc0dd31098ffeda058fe895cf06f'
            'f57528a9358958c2a1ba8d767098ee310a36792c4a3054dcfedfc7c1397c5679')

prepare() {
  rm -rf squashfs-root
  chmod +x "$pkgname-$pkgver.AppImage"
  "./$pkgname-$pkgver.AppImage" --appimage-extract >/dev/null
}

package() {
  install -d "$pkgdir/opt/quickbuds"
  cp -a squashfs-root/. "$pkgdir/opt/quickbuds/"
  # The extracted directories are readable by their owner only.
  chmod -R u=rwX,go=rX "$pkgdir/opt/quickbuds"

  install -Dm755 quickbuds.sh "$pkgdir/usr/bin/quickbuds"
  install -Dm644 quickbuds.desktop "$pkgdir/usr/share/applications/quickbuds.desktop"
  install -Dm644 squashfs-root/usr/share/icons/hicolor/256x256/apps/quickbuds.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/quickbuds.png"
}
