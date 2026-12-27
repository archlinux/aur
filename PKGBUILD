# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=auto-mcs-bin
pkgver=2.4.1
pkgrel=1
pkgdesc="Cross-platform Minecraft server manager (upstream binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/macarooni-man/auto-mcs"
license=('GPL-3.0-only')
# One PyInstaller file with Python, Kivy, SDL2 and Tk in it. These are the
# libraries upstream leaves out of it, the X11 ones SDL2 loads at run time, and
# dbus and xdg-utils, which open the file manager. The app downloads Java itself.
depends=('alsa-lib' 'dbus' 'fontconfig' 'freetype2' 'glibc' 'hicolor-icon-theme'
         'libgcc' 'libglvnd' 'libpulse' 'libstdc++' 'libxcb' 'libxcursor'
         'libxfixes' 'libxi' 'libxrandr' 'ncurses' 'openssl' 'readline'
         'xdg-utils' 'xz' 'zlib')
optdepends=('xdg-desktop-portal: file and folder picker'
            'xorg-xrandr: match the animation speed to the refresh rate')
provides=('auto-mcs')
conflicts=('auto-mcs')
# the Python code is attached to the binary, stripping it can break that
options=('!strip' '!debug')
# The zips only hold the binary, the icons come from the tag.
_raw="https://raw.githubusercontent.com/macarooni-man/auto-mcs/v${pkgver}/other/icon"
source=("auto-mcs.desktop"
        "auto-mcs-${pkgver}-32.png::${_raw}/32x32.png"
        "auto-mcs-${pkgver}-48.png::${_raw}/48x48.png"
        "auto-mcs-${pkgver}-64.png::${_raw}/64x64.png"
        "auto-mcs-${pkgver}-256.png::${_raw}/256x256.png")
source_x86_64=("${url}/releases/download/v${pkgver}/auto-mcs-linux-${pkgver}.zip")
source_aarch64=("${url}/releases/download/v${pkgver}/auto-mcs-linux-arm64-${pkgver}.zip")
sha256sums=('e1b61b27a7e0dc7104c0086e2484de9a083f9779bfb3fe9463bd29d1c59b4817' '9def4323420eca4db86bef2fc15a6de810a24f843b8b44d6f2abe2c7b31bd8e6' 'e41e4f2baeef08056737b27b874a564cf4018b0988a52c8884bc55fc6f022bcb' 'dab247cf0eb73c153b59953a3f718dae2b8ba612c68a1bc7d6b49090c563abaf' 'f2f42dc3dd07c262ff88357faeba9f593a66134a08f67098b958f7abffef8e73')
sha256sums_x86_64=('97595fec34e39eb5e75011e0882fadc43a3add7e968d152f6eb68472ece15487')
sha256sums_aarch64=('8b7194be94c0eb96e06c5c1616f1377b264aa181247e13b186ce669e4b5cc5f5')

package() {
  install -Dm755 auto-mcs "$pkgdir/usr/bin/auto-mcs"
  install -Dm644 auto-mcs.desktop -t "$pkgdir/usr/share/applications"

  local s
  for s in 32 48 64 256; do
    install -Dm644 "auto-mcs-${pkgver}-$s.png" \
      "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/auto-mcs.png"
  done
}
