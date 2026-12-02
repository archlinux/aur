# Maintainer: Dmitrij Vinokour <vinokour.dmitrij@gmail.com>
pkgname=tcg-lightning-staging-bin
_tag=0.1.38-rc.11
pkgver=0.1.38rc.11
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
sha256sums_x86_64=('e4df8b532d5e17c88a13797981725405263d7f9de5fabfb22c141dfa3c3b6334')
sha256sums_aarch64=('18b327b281baa68337f70e04dda987ac8c0caa9679eb92e6917e4537b1ce4c84')

package() {
    bsdtar -xf "${srcdir}/${pkgname}-${pkgver}-${CARCH}.deb"
    bsdtar -xf data.tar.gz -C "${pkgdir}/"
    chmod 755 "${pkgdir}/usr/bin/tcg-lightning-staging"
}
