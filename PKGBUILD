# Maintainer: agony <27015 at riseup dot net>

pkgname=openkara-bin
pkgver=0.29.0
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
sha256sums=('ce7da51a4f821d2011aae21e7f8c354f50673029f2dcc53889fd6ae1cd684680')
sha256sums_x86_64=('8a6e61ffdfd0abc5b1bcf758e0969d11e7eaf26f61b62c84fb6e4b0eb52fe774')
sha256sums_aarch64=('5234c9c411f0fb3a6394780f2d46616bd511b13bb46e653845fa3bc2284b5e0e')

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
