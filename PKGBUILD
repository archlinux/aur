# Maintainer: nl6720 <nl6720@archlinux.org>
# Contributor: Andrejs Mivreņiks <gim at fastmail dot fm>
# Contributor: Jengenijs Protopopovs <jprotopopov1122 at gmail dot com>

pkgname=hunspell-lv
pkgver=1.7.0
pkgrel=1
pkgdesc='Latvian hunspell dictionary'
arch=('any')
url='http://dict.dv.lv/download.php?prj=lv'
license=('LGPL-2.1-or-later')
depends=('hunspell' 'hyphen')
source=("http://dict.dv.lv/download/lv_LV-${pkgver}.zip")
sha256sums=('e3c90869ea0bc20269bdf871618bd0291d9a57d3631a58bd36c76b3471c44223')
sha512sums=('147d157c6844737861bb2cb3c62498ddeff2b5d1f68f5cea7a229ee6ab04ebd4c35ace0444495cb11b9c6bded2893de1871c235269aeff755d29054c399d261c')

package() {
	install -Dm0644 -t "${pkgdir}/usr/share/hunspell/" 'lv_LV.aff' 'lv_LV.dic'

	install -dm0755 "${pkgdir}/usr/share/myspell/dicts"
	ln -s /usr/share/hunspell/lv_LV.aff "${pkgdir}/usr/share/myspell/dicts/"
	ln -s /usr/share/hunspell/lv_LV.dic "${pkgdir}/usr/share/myspell/dicts/"

	install -Dm0644 -t "${pkgdir}/usr/share/hyphen/" 'hyph_lv_LV.dic'
	install -Dm0644 -t "${pkgdir}/usr/share/doc/${pkgname}/" 'README_lv_LV.txt' 'README_hyph_lv_LV.txt' 'Changelog.txt' 'version.txt'
}
