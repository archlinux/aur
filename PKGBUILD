# Maintainer: duanluan <duanluan@outlook.com>

pkgname=tessoa
pkgver=0.33.1
pkgrel=1
pkgdesc='GPU-accelerated file manager with split panes, saved layouts, colored tags and multiple views'
arch=('x86_64')
url='https://tessoa.cn/'
license=('LicenseRef-Proprietary')
depends=('vulkan-icd-loader' 'vulkan-driver' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'wayland' 'hicolor-icon-theme')
options=('!strip')
# upstream etag: "9a40562376c593590d829fd243a4ab87-2"
source=("tessoa-${pkgver}.tar.gz::https://download.tessoa.com/tessoa/latest/tessoa.tar.gz")
sha256sums=('621698dcc8ff0c02cce0f267d6720bcde4a5c279a5273fc8db92328c4d827f87')

package() {
    install -Dm755 "${srcdir}/tessoa/tessoa" "${pkgdir}/usr/bin/tessoa"
    install -Dm644 "${srcdir}/tessoa/tessoa.desktop" "${pkgdir}/usr/share/applications/tessoa.desktop"
    install -Dm644 "${srcdir}/tessoa/tessoa.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/tessoa.png"
    install -Dm644 "${srcdir}/tessoa/THIRD-PARTY-NOTICES.html" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.html"
}
