# Maintainer: Dmitrij Vinokour <vinokour.dmitrij@gmail.com>
pkgname=tcg-lightning-staging-bin
_tag=0.1.38-rc.17
pkgver=0.1.38rc.17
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
sha256sums_x86_64=('2dba1467b38258d95aeb04881d3999a7ea9213808ca655ab8146e76c3440a098')
sha256sums_aarch64=('d06fa147bae07a3132793cd331efa0f3e01f5ae5b269cd264f09bcf4701f74ea')

package() {
    bsdtar -xf "${srcdir}/${pkgname}-${pkgver}-${CARCH}.deb"
    bsdtar -xf data.tar.gz -C "${pkgdir}/"
    chmod 755 "${pkgdir}/usr/bin/tcg-lightning-staging"
}
