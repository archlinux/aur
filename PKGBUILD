# Maintainer: agony <27015 at riseup dot net>

pkgname=openkara-bin
pkgver=0.38.0
pkgrel=1
pkgdesc='Desktop karaoke app with on-device AI stem separation and synced lyrics (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/thedavidweng/openkara'
license=('AGPL-3.0-only')
depends=('alsa-lib' 'cairo' 'fontconfig' 'gdk-pixbuf2' 'glib2' 'glibc' 'gst-plugins-base-libs' 'gst-plugins-good' 'gstreamer' 'gtk4' 'harfbuzz' 'hicolor-icon-theme' 'libpulse' 'libsecret' 'libsoup3' 'libx11' 'pango' 'vulkan-icd-loader' 'webkitgtk-6.0' 'xdg-utils')
optdepends=('gst-libav: AAC and M4A files')
provides=("openkara=${pkgver}")
conflicts=('openkara')
options=('!debug')
source=("openkara-${pkgver}-NOTICE::https://raw.githubusercontent.com/thedavidweng/openkara/v${pkgver}/NOTICE")
source_x86_64=("${url}/releases/download/v${pkgver}/openkara_${pkgver}_amd64.deb")
source_aarch64=("${url}/releases/download/v${pkgver}/openkara_${pkgver}_arm64.deb")
sha256sums=('520a6c03425e4777d7cc557f38f646344675253293345a9aa057a546b81dc379')
sha256sums_x86_64=('e41219da41aa0b98685f1957b5ecc978d3d7958902623ecc9490ec7f278671ca')
sha256sums_aarch64=('88c2e7abd9319430dff999bf931a7e49088c1954634cd6195d06ef94f2ef7f60')

prepare() {
  bsdtar -xf data.tar.gz
  sed -i -e 's|^Exec=/opt/openkara/openkara |Exec=openkara |' -e 's|^MimeType=application/x-openkara-mp3;|MimeType=|' usr/share/applications/openkara.desktop
}

package() {
  install -Dm755 opt/openkara/openkara -t "${pkgdir}/usr/lib/openkara"
  install -Dm644 opt/openkara/oauth/*.json -t "${pkgdir}/usr/lib/openkara/oauth"
  install -d "${pkgdir}/usr/bin"
  ln -s /usr/lib/openkara/openkara "${pkgdir}/usr/bin/openkara"
  install -Dm644 usr/share/applications/openkara.desktop -t "${pkgdir}/usr/share/applications"
  for _size in 256x256 512x512; do
    install -Dm644 "usr/share/icons/hicolor/${_size}/apps/openkara.png" -t "${pkgdir}/usr/share/icons/hicolor/${_size}/apps"
  done
  install -Dm644 "openkara-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
