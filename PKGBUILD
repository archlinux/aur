# Maintainer: Dmitrij Vinokour <vinokour.dmitrij@gmail.com>
pkgname=tcg-lightning-staging-bin
_tag=0.1.38-rc.15
pkgver=0.1.38rc.15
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
sha256sums_x86_64=('e80e83bd5340b11b4c822da2140c9a6a995304c1b38532cde86c93f7b15b9d9f')
sha256sums_aarch64=('1df4939d96b839af49115f02cb9197a10dcaea797c1cf2c8068678ae7d59e710')

package() {
    bsdtar -xf "${srcdir}/${pkgname}-${pkgver}-${CARCH}.deb"
    bsdtar -xf data.tar.gz -C "${pkgdir}/"
    chmod 755 "${pkgdir}/usr/bin/tcg-lightning-staging"
}
