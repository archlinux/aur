# Maintainer: Ivan Malison <IvanMalison@gmail.com>
pkgname=freefall-bin
pkgver=0.11.1
pkgrel=1
pkgdesc='Native Linux WebRTC client and click-through ink overlay for OpenAI Skydive'
arch=('x86_64')
url='https://github.com/colonelpanic8/freefall'
license=('MIT')
conflicts=('freefall' 'freefall-git')
depends=(
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libpipewire'
  'libstdc++'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'mesa'
  'opus'
)
optdepends=(
  'pipewire-pulse: microphone and audio playback via pacat'
  'grim: Wayland screen capture on Hyprland, Sway and Niri'
  'wtype: Wayland text typing on Hyprland, Sway and Niri'
  'ydotool: fallback input injection on generic Wayland compositors'
  'espeak-ng: optional local speech readback (--speak-labels)'
)
options=('!debug')
source=("${url}/releases/download/v0.11.1/freefall-v0.11.1-linux-${CARCH}.tar.gz")
sha256sums=('e429a6dc1209066e38442bd1f1b0d8bb035293a03d81b5e7da72d4ba3ace0f6a')

package() {
  cd "${srcdir}/freefall-v0.11.1-linux-${CARCH}"
  install -Dm755 freefall "${pkgdir}/usr/bin/freefall"
  install -Dm755 freefall-rtc "${pkgdir}/usr/bin/freefall-rtc"
  install -Dm755 freefall-wayland "${pkgdir}/usr/bin/freefall-wayland"
  install -Dm644 freefall.desktop "${pkgdir}/usr/share/applications/freefall.desktop"
  install -Dm644 freefall.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/freefall.svg"
  install -Dm644 freefall.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/freefall.png"
  install -Dm644 io.github.colonelpanic8.freefall.appdata.xml \
    "${pkgdir}/usr/share/metainfo/io.github.colonelpanic8.freefall.appdata.xml"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/freefall/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
