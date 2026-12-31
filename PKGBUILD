# Maintainer: Cosmic Predator <cosmicpredator@proton.me>
pkgname=animoe-bin
_pkgname=AniMoe
pkgver=0.1.0
pkgrel=1
pkgdesc="Native desktop client for AniList"
arch=('x86_64' 'aarch64')
url="https://github.com/CosmicPredator/AniMoe"
license=('GPL-3.0-or-later')
provides=('animoe')
conflicts=('animoe')
depends=('fontconfig' 'freetype2' 'libxkbcommon' 'libxkbcommon-x11' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxrandr' 'libglvnd' 'wayland' 'hicolor-icon-theme' 'desktop-file-utils')
options=('!strip')

_tag='v0.1.0'
_version='0.1.0'
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/CosmicPredator/AniMoe/releases/download/${_tag}/AniMoe-${_version}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/CosmicPredator/AniMoe/releases/download/${_tag}/AniMoe-${_version}-linux-arm64.tar.gz")
sha256sums_x86_64=('c86fb13ffab2bce07e23c0e17b33de5f83fac69530656f749344f51ea333e7cb')
sha256sums_aarch64=('f731ed958639a07585b433d43b4a1828a89f8b9f9de7a3b415a5d3eb3a5446f7')

package() {
    install -Dm755 "${srcdir}/animoe" "${pkgdir}/usr/bin/animoe"
    install -Dm644 "${srcdir}/dev.animoe.desktop" "${pkgdir}/usr/share/applications/dev.animoe.desktop"
    install -Dm644 "${srcdir}/dev.animoe.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/dev.animoe.png"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
