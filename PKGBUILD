# Maintainer: Neal Peng<vimlinux@proton.me>
pkgname=cloudy-bin
pkgver=1.5.10
pkgrel=1
pkgdesc="Third-party NetEase Cloud Music desktop client"
arch=('x86_64' 'aarch64')
url="https://github.com/nya-owo/cloudy"
license=('AGPL-3.0-only')
depends=(
  'alsa-lib'
  'glib2'
  'gtk4'
  'hicolor-icon-theme'
  'webkit2gtk-4.1'
)
optdepends=(
  'libayatana-appindicator: system tray icon support'
)
provides=('cloudy')
conflicts=('cloudy')
options=(!strip !debug)

source_x86_64=("https://github.com/nya-owo/cloudy/releases/download/v${pkgver}/cloudy-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("https://github.com/nya-owo/cloudy/releases/download/v${pkgver}/cloudy-${pkgver}-linux-arm64.tar.gz")

sha256sums_x86_64=('12e2785dde5e6972f851386e9845e9961f98243c097b16d05224cfe0ebd362a4')
sha256sums_aarch64=('bdd93d03f3233a30e443c84f895700a2a9e046e9877541e95b1f441674d546ac')

package() {
  install -Dm755 "${srcdir}/cloudy" "${pkgdir}/usr/bin/cloudy"
  install -Dm644 "${srcdir}/cloudy.desktop" "${pkgdir}/usr/share/applications/cloudy.desktop"
  install -Dm644 "${srcdir}/cloudy.png" "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/cloudy.png"
}
