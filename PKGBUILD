pkgname="circadian-todos"
pkgver="0.1.1"
pkgrel="2"
pkgdesc="A simple keyboard-first todo manager"
arch=("x86_64")
url="https://codeberg.org/wayfarer/Circadian"
license=("GPL-3.0-only")
groups=("wayfarer")
depends=("python-pyqt6" "python3")
source=("${pkgname}-${pkgver}.zip::${url}/archive/v${pkgver}.zip")
sha512sums=("2f10d62cde915685d526fc81a792b4a196e72be2ed9ffefba79a96fffd5c134b85f5bc101f1cd0c247f03a40e2d1e14415d1a7855b3dab79d9e03acc38a5ae26")

package() {
	install -Dm755 "${srcdir}/circadian/src/circadian.py" "${pkgdir}/usr/bin/circadian-todos"

	install -Dm644 "${srcdir}/circadian/build/Circadian.desktop" "${pkgdir}/usr/share/applications/Circadian.desktop"
}