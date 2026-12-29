# Maintainer: Ivan Malison <IvanMalison@gmail.com>
pkgname=freefall-bin
pkgver=0.22.0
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
source=("${url}/releases/download/v0.22.0/freefall-v0.22.0-linux-${CARCH}.tar.gz")
sha256sums=('ae04359ff982051904716c1fea3e4a572dc58715ab613344451024b8449d21c5')

package() {
  cd "${srcdir}/freefall-v0.22.0-linux-${CARCH}"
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
  install -Dm644 Inter-LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/Inter-LICENSE.txt"
  install -Dm644 KaTeX-fonts-LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/KaTeX-fonts-LICENSE.txt"
}
