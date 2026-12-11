pkgname="circadian-todos"
pkgver="0.1.0"
pkgrel="1"
pkgdesc="A simple keyboard-first todo manager"
arch=("x86_64")
url="https://codeberg.org/wayfarer/Circadian"
license=("GPL-3.0-only")
groups=("wayfarer")
depends=("python-pyqt6" "python3")
source=("${pkgname}-${pkgver}.zip::${url}/archive/v${pkgver}.zip")
sha512sums=("1eb8d276355b074588cdb7fb95bb058e75f0bd8541cde6f1856b7b4c85c5869a4aa215e0d9e9f3f58a0cf5f160ec091463829faa08b717ea7fdc885b34866ced")

package() {
	install -Dm755 "${srcdir}/circadian/src/circadian.py" "${pkgdir}/usr/bin/circadian-todos"

	install -Dm644 "${srcdir}/circadian/build/Circadian.desktop" "${pkgdir}/usr/share/applications/Circadian.desktop"
}