pkgname='ttf-ioskeley-mono-nerd'
pkgdesc="An open programming typeface built on Iosevka. Compact, geometric, and tuned for editors and terminals."
pkgver=2.2.0
pkgrel=1
arch=('any')
_giturl="ahatem/IoskeleyMono"
url="https://github.com/${_giturl}"
license=('OFL-1.1')
depends=('fontconfig')
source=("${pkgname}-${pkgver}-norm.zip::${url}/releases/download/v${pkgver}/IoskeleyMono-NerdFont.zip"
	"${pkgname}-${pkgver}-term.zip::${url}/releases/download/v${pkgver}/IoskeleyMono-Term-NerdFont.zip"
	"${pkgname}-${pkgver}-nl.zip::${url}/releases/download/v${pkgver}/IoskeleyMono-NL-NerdFont.zip"
	"https://raw.githubusercontent.com/${_giturl}/refs/tags/v${pkgver}/LICENSE")
sha256sums=('6d216e793d3eb3e80c10f85f330d7a4d46317cfd5b0e4c4cd7021d1c108c160e'
	'25c601b1a561f73cbb0366931148861451a972463718d25e76bf869fd3d54754'
	'2ef00c1b59a5841516b267cf810e529f140893df04c85dcd1d7df09455299501'
	'1084285bd2bddf706d566e11a92fcbae2706da4a8eafac49ed34c871d01fb7fe')

package() {
	install -Dm644 -t "${pkgdir}/usr/share/fonts/TTF" {SemiCondensed,Normal}/*.ttf 
	install -Dm644 -t "${pkgdir}/usr/share/licences/$pkgname" ${srcdir}/LICENSE
}
