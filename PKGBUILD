# Maintainer: Cosmic Predator <cosmicpredator@proton.me>
pkgname=animoe-bin
_pkgname=AniMoe
pkgver=0.1.1
pkgrel=1
pkgdesc="Native desktop client for AniList"
arch=('x86_64' 'aarch64')
url="https://github.com/CosmicPredator/AniMoe"
license=('GPL-3.0-or-later')
provides=('animoe')
conflicts=('animoe')
depends=('fontconfig' 'freetype2' 'libxkbcommon' 'libxkbcommon-x11' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxrandr' 'libglvnd' 'wayland' 'hicolor-icon-theme' 'desktop-file-utils')
options=('!strip')

_tag='v0.1.1'
_version='0.1.1'
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/CosmicPredator/AniMoe/releases/download/${_tag}/AniMoe-${_version}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/CosmicPredator/AniMoe/releases/download/${_tag}/AniMoe-${_version}-linux-arm64.tar.gz")
sha256sums_x86_64=('38b1e015f2f18acacd1483a68d914246252114d8cef4541f13d24c9cbf630fd5')
sha256sums_aarch64=('da47a271fd128db8557661e49011955b62bb606c19d8170931fcfeef411c24e3')

package() {
    install -Dm755 "${srcdir}/animoe" "${pkgdir}/usr/bin/animoe"
    install -Dm644 "${srcdir}/dev.animoe.desktop" "${pkgdir}/usr/share/applications/dev.animoe.desktop"
    install -Dm644 "${srcdir}/dev.animoe.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/dev.animoe.png"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
