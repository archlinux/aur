# Maintainer: Neal Peng<vimlinux@proton.me>
pkgname=cloudy-bin
pkgver=1.5.5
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
sha256sums_x86_64=('0d5ed101fe50a36c99e3b4fb3ea069994336ca28ab7dc9fe0a85c45de882cad4')
sha256sums_aarch64=('ae11817486919bee04c34a3396ea2921f55db896cd8d221d7df95b2708d773dd')

package() {
    install -Dm755 "${srcdir}/cloudy" "${pkgdir}/usr/bin/cloudy"
    install -Dm644 "${srcdir}/cloudy.desktop" "${pkgdir}/usr/share/applications/cloudy.desktop"
    install -Dm644 "${srcdir}/cloudy.png" "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/cloudy.png"
}
