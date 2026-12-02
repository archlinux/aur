# Maintainer: Th30 <ras-theo at monemail dot com>

pkgname=easyeffects-bundy01-presets
_origin=EasyEffects-Presets
pkgver=3.2
pkgrel=1
pkgdesc="Community Presets for Easyeffects: Bose, Music, Serie&Film, Sony and TV&Docu"
arch=('any')
url="https://github.com/Bundy01/${_origin}"
license=('MIT')
depends=(
	calf
	easyeffects
	lsp-plugins-lv2
	mda.lv2
)
source=("${_origin}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('51e50a9bad791d059f351c1f58f33d493c41fd5e1c4862594b7b39e755726098')

package()
{
	cd "${_origin}-${pkgver}"
	install -dm755 "${pkgdir}/usr/share/easyeffects/output/Bundy01-Presets"
	install -m644 Bose.json "${pkgdir}/usr/share/easyeffects/output/Bundy01-Presets"
	install -m644 Music.json "${pkgdir}/usr/share/easyeffects/output/Bundy01-Presets"
	install -m644 Serie\&Film.json "${pkgdir}/usr/share/easyeffects/output/Bundy01-Presets"
	install -m644 Sony.json "${pkgdir}/usr/share/easyeffects/output/Bundy01-Presets"
	install -m644 TV\&Docu.json "${pkgdir}/usr/share/easyeffects/output/Bundy01-Presets"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
