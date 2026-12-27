_pkgname=wadmaker
pkgbase=$_pkgname-bin
pkgname=("$_pkgname-bin" "spritemaker-bin" "modeltexturemaker-bin")
pkgver=1.4.2
pkgrel=1
pkgdesc="Command-line tools for making/extracting Half-Life textures and sprites"
arch=('x86_64')
url="https://github.com/pwitvoet/wadmaker"
license=('MIT')
source=("$_pkgname-$pkgver.zip::https://github.com/pwitvoet/wadmaker/releases/download/1.4.2/WadMaker_1.4.2_linux64.zip"
		"LICENSE::https://github.com/pwitvoet/wadmaker/raw/refs/tags/${pkgver}/LICENSE")
sha256sums=('138f62e7fb7bef89d60c3239f4774966dcb90042403b2c16b50324abc1b4c3c6'
			'204f73a8f368bd8d059edac1c54f21ec80e0498ecc38d92ee33fba7b2265c535')

package_wadmaker-bin() {
	provides=($pkgname=$pkgver)
	install -Dm755 "${srcdir}/WadMaker_${pkgver}_linux64/WadMaker" "${pkgdir}/usr/bin/wadmaker"
	install -Dm644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

package_spritemaker-bin() {
	provides=($pkgname=$pkgver)
	install -Dm755 "${srcdir}/WadMaker_${pkgver}_linux64/SpriteMaker" "${pkgdir}/usr/bin/spritemaker"
	install -Dm644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

package_modeltexturemaker-bin() {
	provides=($pkgname=$pkgver)
	install -Dm755 "${srcdir}/WadMaker_${pkgver}_linux64/ModelTextureMaker" "${pkgdir}/usr/bin/modeltexturemaker"
	install -Dm644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
