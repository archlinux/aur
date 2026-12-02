# Maintainer: Dmitrij Vinokour <vinokour.dmitrij@gmail.com>
pkgname=tcg-lightning-staging-bin
_tag=0.1.38-rc.12
pkgver=0.1.38rc.12
pkgrel=1
pkgdesc="Staging builds of TCG Lightning, Magic: The Gathering deck building app with Scryfall, EDHREC, Archidekt, Commander Spellbook support"
arch=('x86_64' 'aarch64')
url="https://github.com/Dimfred/tcg-lightning"
license=('custom')
depends=('webkit2gtk-4.1' 'gtk3')
provides=('tcg-lightning-staging')
conflicts=('tcg-lightning-staging')
source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::https://github.com/Dimfred/tcg-lightning/releases/download/v${_tag}/linux-tcg-lightning-staging_${_tag}_amd64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::https://github.com/Dimfred/tcg-lightning/releases/download/v${_tag}/linux-tcg-lightning-staging_${_tag}_arm64.deb")
sha256sums_x86_64=('18d4f00d39a1923bc2a1b38fe73ec966d9c9ac87c4ef597acd7c70a6968e5336')
sha256sums_aarch64=('c603446eb5f978fc2c7c56d5a43a899a3939e84a6c3f309c4012b273ef94eb2d')

package() {
    bsdtar -xf "${srcdir}/${pkgname}-${pkgver}-${CARCH}.deb"
    bsdtar -xf data.tar.gz -C "${pkgdir}/"
    chmod 755 "${pkgdir}/usr/bin/tcg-lightning-staging"
}
