# Maintainer: duanluan <duanluan@outlook.com>

pkgname=tessoa
pkgver=0.34.1
pkgrel=1
pkgdesc='GPU-accelerated file manager with split panes, saved layouts, colored tags and multiple views'
arch=('x86_64')
url='https://tessoa.cn/'
license=('LicenseRef-Proprietary')
depends=('vulkan-icd-loader' 'vulkan-driver' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'wayland' 'hicolor-icon-theme')
options=('!strip')
# upstream etag: "fe07a3b3345069353f18c4db27c6e352-2"
source=("tessoa-${pkgver}.tar.gz::https://download.tessoa.com/tessoa/latest/tessoa.tar.gz")
sha256sums=('b0df71218bd0fd00a0b36dd320878c6172622b19cfe6aa37a517e0ec5fa5f82e')

package() {
    install -Dm755 "${srcdir}/tessoa/tessoa" "${pkgdir}/usr/bin/tessoa"
    install -Dm644 "${srcdir}/tessoa/tessoa.desktop" "${pkgdir}/usr/share/applications/tessoa.desktop"
    install -Dm644 "${srcdir}/tessoa/tessoa.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/tessoa.png"
    install -Dm644 "${srcdir}/tessoa/THIRD-PARTY-NOTICES.html" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.html"
}
