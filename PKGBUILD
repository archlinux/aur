# Maintainer: blucher <rus.bondarenko2007@gmail.com>
pkgname=kaltvox-bin
pkgver=0.1.3
pkgrel=1
pkgdesc='Fast local desktop music player built with Rust and Tauri (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/BlucherSKK/KaltVox'
license=('GPL-3.0-or-later')
depends=('alsa-lib' 'gcc-libs' 'glibc' 'gtk3' 'hicolor-icon-theme' 'webkit2gtk-4.1')
optdepends=('xdg-desktop-portal: native folder chooser dialog')
provides=('kaltvox')
conflicts=('kaltvox')
source_x86_64=("https://github.com/BlucherSKK/KaltVox/releases/download/v${pkgver}/kaltvox-v${pkgver}-linux-x86_64-gnu.tar.gz")
source_aarch64=("https://github.com/BlucherSKK/KaltVox/releases/download/v${pkgver}/kaltvox-v${pkgver}-linux-aarch64-gnu.tar.gz")
sha256sums_x86_64=('6fb1be6dc1432da0eec9e9b0d85e97e05740d2bd2db51764c599f1249851a7e8')
sha256sums_aarch64=('8ea2a13abc406b91e8b149d7a6219bcd24b0305685fee810423e9336fed4f19c')

package() {
    local dir="kaltvox-v${pkgver}-linux-${CARCH}-gnu"
    install -Dm755 "${srcdir}/${dir}/kaltvox" "${pkgdir}/usr/bin/kaltvox"
    install -Dm644 "${srcdir}/${dir}/kaltvox.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/kaltvox.svg"
    install -Dm644 "${srcdir}/${dir}/kaltvox.desktop" "${pkgdir}/usr/share/applications/kaltvox.desktop"
    install -Dm644 "${srcdir}/${dir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/${dir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
