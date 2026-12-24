# Maintainer: Neal Peng<vimlinux@proton.me>
pkgname=cloudy-bin
pkgver=1.5.2
pkgrel=1
pkgdesc="Third-party NetEase Cloud Music desktop client"
arch=('x86_64' 'aarch64')
url="https://github.com/nya-owo/cloudy"
license=('AGPL-3.0-only')
depends=(
    'alsa-lib'
    'glib2'
    'gtk3'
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
sha256sums_x86_64=('2e8aa56ff182283c9f0a32a592ed40beff6bcc6181b707f9f601d43d8044cab0')
sha256sums_aarch64=('e05e8e7de0e8593aac0a04b85f572bf695b324e7e5ac9f0299800891e50c0a27')

package() {
    install -Dm755 "${srcdir}/cloudy" "${pkgdir}/usr/bin/cloudy"
    install -Dm644 "${srcdir}/cloudy.desktop" "${pkgdir}/usr/share/applications/cloudy.desktop"
    install -Dm644 "${srcdir}/cloudy.png" "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/cloudy.png"
}
