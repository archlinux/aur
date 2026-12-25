# Maintainer: Neal Peng<vimlinux@proton.me>
pkgname=cloudy-bin
pkgver=1.5.3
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
sha256sums_x86_64=('87e8eb42daca2155b617819a43e5101c09b7f73fe90fde59e4a3d0c84b53ca1b')
sha256sums_aarch64=('6a1dd3402b8abda043ff6ff1a53c3c15c763e7322200ac61ab29a08d95f87384')

package() {
    install -Dm755 "${srcdir}/cloudy" "${pkgdir}/usr/bin/cloudy"
    install -Dm644 "${srcdir}/cloudy.desktop" "${pkgdir}/usr/share/applications/cloudy.desktop"
    install -Dm644 "${srcdir}/cloudy.png" "${pkgdir}/usr/share/icons/hicolor/1024x1024/apps/cloudy.png"
}
