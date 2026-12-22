# Maintainer: SatoshiMoto

pkgname=megabasterd
pkgver=1.0.30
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
  "megabasterd2.sh"
  "io.github.tonikelope.megabasterd2.desktop"
  "app-spade.png::https://raw.githubusercontent.com/tonikelope/megabasterd/${pkgver}/src/ui/assets/app-spade.png"
)
source_aarch64=("${url}/releases/download/${pkgver}/MegaBasterd2-${pkgver}-Linux-arm64.zip"
  "megabasterd2.sh"
  "io.github.tonikelope.megabasterd2.desktop"
  "app-spade.png::https://raw.githubusercontent.com/tonikelope/megabasterd/${pkgver}/src/ui/assets/app-spade.png"
)
sha256sums_x86_64=('eb14451357147e455089233ab3661f91c127578af9eceac7148a5201bcbd4585'
                   'c7e0714461032b06edb259b446f06e41f8ae19041e341d538b61329600adea85'
                   'ddf5144dcf6fdd17810f12befffa61b73b5e60931b7dafb054947f4484d736ac'
                   '6faba3d4922d09118ac8677b1d044726f57e13d0aa061885130638c3624ee193')
sha256sums_aarch64=('d89c7c32661aa6abf2e0a442684ef182d01e11adc48b991258a44cce3f1b7126'
                    'c7e0714461032b06edb259b446f06e41f8ae19041e341d538b61329600adea85'
                    'ddf5144dcf6fdd17810f12befffa61b73b5e60931b7dafb054947f4484d736ac'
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

  install -Dm755 megabasterd2.sh "$pkgdir/usr/bin/megabasterd2"
  install -Dm644 "$srcdir/$_app/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 app-spade.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/io.github.tonikelope.megabasterd2.png"
  install -Dm644 io.github.tonikelope.megabasterd2.desktop \
    "$pkgdir/usr/share/applications/io.github.tonikelope.megabasterd2.desktop"
}
