# Maintainer: agony <27015 at riseup dot net>

pkgname=openkara-bin
pkgver=0.34.1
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
sha256sums_x86_64=('1e537b40e766b727ea6e851ca5685f91bd91a4c74ce8d82c978fc6b325f9e25a')
sha256sums_aarch64=('0325e2f3dde92042655e7b2222806575126afab56b24db43e8240b3edacd8475')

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
