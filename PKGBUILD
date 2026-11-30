# Maintainer: Dmitrij Vinokour <vinokour.dmitrij@gmail.com>
pkgname=tcg-lightning-staging-bin
_tag=0.1.38-rc.10
pkgver=0.1.38rc.10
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
sha256sums_x86_64=('a9d9705b0af75d288b21b3f148b5fd01aa949d0cd61600820c1c0c045cf9591a')
sha256sums_aarch64=('384468da21311f052d3281a2030580f15eb8e3b061fa7b152b108409c4802581')

package() {
    bsdtar -xf "${srcdir}/${pkgname}-${pkgver}-${CARCH}.deb"
    bsdtar -xf data.tar.gz -C "${pkgdir}/"
    chmod 755 "${pkgdir}/usr/bin/tcg-lightning-staging"
}
