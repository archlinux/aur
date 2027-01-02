# Maintainer: saatvik333 <saatvik333sharma@gmail.com>
pkgname=bloodcube-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Native Rubik's cube webcam scanner, 3-method solver, and 3D voice coach written in Blood"
arch=('x86_64')
url="https://github.com/saatvik333/bloodcube"
license=('MIT')
provides=('bloodcube')
conflicts=('bloodcube')
depends=(
  'fontconfig'
  'freetype2'
  'glibc'
  'harfbuzz'
  'libxcb'
  'libxkbcommon'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'pipewire-audio: spoken move-by-move voice instructions via pw-play'
  'libpulse: spoken move-by-move voice instructions via paplay'
  'alsa-utils: spoken move-by-move voice instructions via aplay'
)
options=('!strip' '!debug')
source=("bloodcube-${pkgver}-linux-x86_64.tar.gz::${url}/releases/download/v${pkgver}/bloodcube-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('735f1abeee9503cd1e8808ac00479bc6fc3acc0424b551911422736db138d7dd')

package() {
  cd "${srcdir}/bloodcube-${pkgver}-linux-x86_64"
  install -Dm755 "bin/bloodcube" "${pkgdir}/usr/bin/bloodcube"
  install -Dm755 "lib/bloodcube/libwgpu_native.so" "${pkgdir}/usr/lib/bloodcube/libwgpu_native.so"
  install -Dm644 share/bloodcube/voice/*.wav -t "${pkgdir}/usr/share/bloodcube/voice"
  install -Dm644 "share/applications/bloodcube.desktop" "${pkgdir}/usr/share/applications/bloodcube.desktop"
  install -Dm644 "share/icons/hicolor/scalable/apps/bloodcube.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/bloodcube.svg"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "THIRD-PARTY-NOTICES.md" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.md"
}
