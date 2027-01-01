# Maintainer: Satont <satontworldwide@gmail.com>
pkgname=twirchat-bin
pkgver=1.28.13
pkgrel=1
pkgdesc='Multi-platform desktop chat client for Twitch, YouTube, Kick, and VK Play Live'
arch=('x86_64')
url='https://github.com/Satont/twirchat'
license=('MIT')
depends=(
  'glibc'
  'gcc-libs'
  'fontconfig'
  'hicolor-icon-theme'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'libxcb'
)
optdepends=(
  'xdg-utils: open links in the default browser'
  'libnotify: desktop notifications'
  'libcanberra: notification sound effects'
  'pipewire-audio: notification sound playback'
)
provides=('twirchat')
conflicts=('twirchat')
options=('!strip' '!debug')
source=("twirchat-${pkgver}.tar.gz::https://github.com/Satont/twirchat/releases/download/v1.28.13/dev.twirchat.app-linux-x64-Portable.tar.gz")
sha256sums=('d5589a2c17ad9703ce5f672643dcbba866573f6468ba7f708407dfb6b829959e')

package() {
  cd "${srcdir}/twirchat"
  install -Dm755 twirchat "${pkgdir}/usr/bin/twirchat"
  install -Dm644 dev.twirchat.app.desktop "${pkgdir}/usr/share/applications/dev.twirchat.app.desktop"
  sed -i 's|^Exec=twirchat |Exec=/usr/bin/twirchat |' "${pkgdir}/usr/share/applications/dev.twirchat.app.desktop"
  install -Dm644 icon.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/dev.twirchat.app.png"
  install -Dm644 icon.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/dev.twirchat.app.svg"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
