# Maintainer: duanluan <duanluan@outlook.com>

pkgname=tessoa
pkgver=0.34.0
pkgrel=1
pkgdesc='GPU-accelerated file manager with split panes, saved layouts, colored tags and multiple views'
arch=('x86_64')
url='https://tessoa.cn/'
license=('LicenseRef-Proprietary')
depends=('vulkan-icd-loader' 'vulkan-driver' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'wayland' 'hicolor-icon-theme')
options=('!strip')
# upstream etag: "190745ca820ddb6ed6d0fb2d14d0c5b8-2"
source=("tessoa-${pkgver}.tar.gz::https://download.tessoa.com/tessoa/latest/tessoa.tar.gz")
sha256sums=('475e68ce3a036e47c72a3d59cca8215c77b00ab3ca188fea3572cc739481d528')

package() {
    install -Dm755 "${srcdir}/tessoa/tessoa" "${pkgdir}/usr/bin/tessoa"
    install -Dm644 "${srcdir}/tessoa/tessoa.desktop" "${pkgdir}/usr/share/applications/tessoa.desktop"
    install -Dm644 "${srcdir}/tessoa/tessoa.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/tessoa.png"
    install -Dm644 "${srcdir}/tessoa/THIRD-PARTY-NOTICES.html" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.html"
}
