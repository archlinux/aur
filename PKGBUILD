# Maintainer: Cosmic Predator <cosmicpredator@proton.me>
pkgname=animoe-bin
_pkgname=AniMoe
pkgver=0.1.2
pkgrel=1
pkgdesc="Native desktop client for AniList"
arch=('x86_64' 'aarch64')
url="https://github.com/CosmicPredator/AniMoe"
license=('GPL-3.0-or-later')
provides=('animoe')
conflicts=('animoe')
depends=('fontconfig' 'freetype2' 'libxkbcommon' 'libxkbcommon-x11' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxrandr' 'libglvnd' 'wayland' 'hicolor-icon-theme' 'desktop-file-utils')
options=('!strip')

_tag='v0.1.2'
_version='0.1.2'
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/CosmicPredator/AniMoe/releases/download/${_tag}/AniMoe-${_version}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/CosmicPredator/AniMoe/releases/download/${_tag}/AniMoe-${_version}-linux-arm64.tar.gz")
sha256sums_x86_64=('553244bba96e444f5c52cb14e495ae295cb35a1146641b4128c3f1db3da71262')
sha256sums_aarch64=('3e5addf8ad685f8934b156126b97de16c788c8ae096a3fbf5d5d74b5c7728f80')

package() {
    install -Dm755 "${srcdir}/animoe" "${pkgdir}/usr/bin/animoe"
    install -Dm644 "${srcdir}/dev.animoe.desktop" "${pkgdir}/usr/share/applications/dev.animoe.desktop"
    install -Dm644 "${srcdir}/dev.animoe.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/dev.animoe.png"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
