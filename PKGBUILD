# Maintainer: SatoshiMoto

pkgname=megabasterd
pkgver=1.0.34
pkgrel=1
epoch=1
pkgdesc="Yet another unofficial (and ugly) cross-platform MEGA downloader/uploader/streaming suite"
arch=('x86_64' 'aarch64')
url="https://github.com/tonikelope/megabasterd"
license=('GPL-3.0-or-later')
depends=('dbus' 'fontconfig' 'freetype2' 'gcc-libs' 'glibc' 'libglvnd' 'libx11' 'libxcb'
  'libxcomposite' 'libxcursor' 'libxdamage' 'libxext' 'libxfixes' 'libxi' 'libxinerama'
  'libxkbcommon' 'libxkbcommon-x11' 'libxrandr' 'libxrender' 'systemd-libs' 'wayland'
  'xcb-util' 'xcb-util-cursor' 'xcb-util-image' 'xcb-util-keysyms' 'xcb-util-renderutil'
  'xcb-util-wm')
provides=('megabasterd')
conflicts=('megabasterd-bin' 'megabasterd-jar')
options=('!strip')

source_x86_64=("${url}/releases/download/${pkgver}/MegaBasterd2-${pkgver}-Linux-x64.zip"
  "app-spade.png::https://raw.githubusercontent.com/tonikelope/megabasterd/${pkgver}/src/ui/assets/app-spade.png"
)
source_aarch64=("${url}/releases/download/${pkgver}/MegaBasterd2-${pkgver}-Linux-arm64.zip"
  "app-spade.png::https://raw.githubusercontent.com/tonikelope/megabasterd/${pkgver}/src/ui/assets/app-spade.png"
)
sha256sums_x86_64=('bdba2c1ac7d00472940afe166eaa127ed61d4c0db0d5617189a78ddd8c6d38da'
                   '6faba3d4922d09118ac8677b1d044726f57e13d0aa061885130638c3624ee193')
sha256sums_aarch64=('ea4e3fc0fcc8d7fe4f6a34ca7bbe334f2946dad4e97e31d5586493cd215886f1'
                    '6faba3d4922d09118ac8677b1d044726f57e13d0aa061885130638c3624ee193')

package() {
  local _arch=x64
  [[ $CARCH == aarch64 ]] && _arch=arm64
  local _app="MegaBasterd2-${pkgver}-Linux-${_arch}"

  install -d "$pkgdir/opt/megabasterd2"
  cp -a "$srcdir/$_app/." "$pkgdir/opt/megabasterd2/"
  rm -f "$pkgdir/opt/megabasterd2/LICENSE"
  chmod 755 "$pkgdir/opt/megabasterd2/bin/megabasterd2" \
    "$pkgdir/opt/megabasterd2/bin/media/ffmpeg" \
    "$pkgdir/opt/megabasterd2/bin/media/ffprobe"

  install -Dm755 /dev/stdin "$pkgdir/usr/bin/megabasterd2" << 'WRAPPER'
#!/bin/sh
exec /opt/megabasterd2/bin/megabasterd2 "$@"
WRAPPER
  install -Dm644 "$srcdir/$_app/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/app-spade.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/io.github.tonikelope.megabasterd2.png"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/io.github.tonikelope.megabasterd2.desktop" << 'DESKTOP'
[Desktop Entry]
Type=Application
Name=MegaBasterd2
Comment=Yet another unofficial (and ugly) cross-platform MEGA downloader/uploader/streaming suite
Icon=io.github.tonikelope.megabasterd2
TryExec=megabasterd2
Exec=megabasterd2 %U
Terminal=false
Categories=Network;FileTransfer;
StartupWMClass=io.github.tonikelope.megabasterd2
DESKTOP
}
