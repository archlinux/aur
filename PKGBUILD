# Maintainer: blucher <rus.bondarenko2007@gmail.com>
pkgname=kaltvox-bin
pkgver=0.0.1
pkgrel=1
pkgdesc='Fast local desktop music player built with Rust and egui (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/BlucherSKK/KaltVox'
license=('GPL-3.0-or-later')
depends=('alsa-lib' 'gcc-libs' 'glibc' 'hicolor-icon-theme')
optdepends=('xdg-desktop-portal: native folder chooser dialog')
provides=('kaltvox')
conflicts=('kaltvox')
source_x86_64=("https://github.com/BlucherSKK/KaltVox/releases/download/v${pkgver}/kaltvox-v${pkgver}-linux-x86_64-gnu.tar.gz")
source_aarch64=("https://github.com/BlucherSKK/KaltVox/releases/download/v${pkgver}/kaltvox-v${pkgver}-linux-aarch64-gnu.tar.gz")
sha256sums_x86_64=('244f7b167f882b02895d5115f290239b92b36019ef99aa4113180798bc2272db')
sha256sums_aarch64=('71656d758bac7e531673bfb2da1f3fb6a6ffca1a1ed64f974d34e957b5ee0373')

package() {
    local dir="kaltvox-v${pkgver}-linux-${CARCH}-gnu"
    install -Dm755 "${srcdir}/${dir}/kaltvox" "${pkgdir}/usr/bin/kaltvox"
    install -Dm644 "${srcdir}/${dir}/kaltvox.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/kaltvox.svg"
    install -Dm644 "${srcdir}/${dir}/kaltvox.desktop" "${pkgdir}/usr/share/applications/kaltvox.desktop"
    install -Dm644 "${srcdir}/${dir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/${dir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
