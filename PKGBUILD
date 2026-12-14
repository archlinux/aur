# Maintainer: bjorkalx <aur.operator320@passmail.net>

pkgbase=wowsims-forever-bin
pkgname=('wowsims-forever-bin' 'wowsims-forever-cli-bin')
pkgver=1.0.53
pkgrel=1
pkgdesc="World of Warcraft Forever DPS and gear simulator (prebuilt binaries)"
arch=('x86_64' 'aarch64')
url="https://github.com/wowsims/forever"
license=('MIT')
options=('!strip' '!debug')
source=(
    "wowsims-forever-${pkgver}-LICENSE::https://raw.githubusercontent.com/wowsims/forever/v${pkgver}/LICENSE"
)
source_x86_64=(
    "wowsimforever-${pkgver}-linux-amd64.zip::${url}/releases/download/v${pkgver}/wowsimforever_linux_amd64.zip"
    "wowsimcli-${pkgver}-linux-amd64.zip::${url}/releases/download/v${pkgver}/wowsimcli_linux_amd64.zip"
)
source_aarch64=(
    "wowsimforever-${pkgver}-linux-arm64.zip::${url}/releases/download/v${pkgver}/wowsimforever_linux_arm64.zip"
    "wowsimcli-${pkgver}-linux-arm64.zip::${url}/releases/download/v${pkgver}/wowsimcli_linux_arm64.zip"
)
sha256sums=(
    '3f15baa7d26d5ad9bb2284fbd826617dacecb17ab9ce304b12620f92f69978a7'
)
sha256sums_x86_64=(
    '715d5946b1837fd12dea38306602ac7c48b7131875c705a28ab37fe4d388ab2f'
    '02cde757f5bd3d01c41c9d548289daa4fa3d9b1b5103274556f0af7067282009'
)
sha256sums_aarch64=(
    '9e4ca6be150bfa6d4ad9406cae81238f7975556e28e0a74f806a460dd971b370'
    '0b55ae03d1ccf59d04479da24a71b9748e4fec996f3752e2dca32004998d2c53'
)

package_wowsims-forever-bin() {
    pkgdesc="World of Warcraft Forever local web simulator (prebuilt binary)"
    provides=('wowsims-forever')
    conflicts=('wowsims-forever')
    optdepends=('wowsims-forever-cli-bin: command line simulator tool')

    install -Dm755 "${srcdir}/wowsimforever" "${pkgdir}/usr/bin/wowsimforever"
    install -Dm644 "${srcdir}/wowsims-forever-${pkgver}-LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

package_wowsims-forever-cli-bin() {
    pkgdesc="World of Warcraft Forever command line simulator tool (prebuilt binary)"
    provides=('wowsims-forever-cli')
    conflicts=('wowsims-forever-cli')

    install -Dm755 "${srcdir}/wowsimcli" "${pkgdir}/usr/bin/wowsimcli"
    install -Dm644 "${srcdir}/wowsims-forever-${pkgver}-LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
