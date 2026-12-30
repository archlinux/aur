# Maintainer: blucher <rus.bondarenko2007@gmail.com>
pkgname=kaltvox-bin
pkgver=0.1.4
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
sha256sums_x86_64=('92f42399deaef182bd409dd8fd0aad6c6e7674521a7a8d128d2821ead1964608')
sha256sums_aarch64=('d2f259f5d7ffb31ba33a6892d9a66b44d35021a88fcb33191fcbffe8120fd683')

package() {
    local dir="kaltvox-v${pkgver}-linux-${CARCH}-gnu"
    install -Dm755 "${srcdir}/${dir}/kaltvox" "${pkgdir}/usr/bin/kaltvox"
    install -Dm644 "${srcdir}/${dir}/kaltvox.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/kaltvox.svg"
    install -Dm644 "${srcdir}/${dir}/kaltvox.desktop" "${pkgdir}/usr/share/applications/kaltvox.desktop"
    install -Dm644 "${srcdir}/${dir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/${dir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
