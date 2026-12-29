# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
pkgname=steam-controller-calibration
pkgver=1.2.1
pkgrel=1
pkgdesc="Steam Controller Sticks Calibration Tool"
arch=('any')
url="https://github.com/omltcat/steam-controller-calibration"
license=('AGPL-3.0-or-later')
depends=('python' 'python-pysdl3' 'sdl3' 'hicolor-icon-theme' 'bash')
makedepends=('gendesk')
source=("${pkgname}-${pkgver}.tar.gz::$url/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('faeab3838713eec90d32561b6d1d13effcfea89088030efb294beebcf03453c6')

prepare() {
	cd "$srcdir"
	gendesk -n \
	-f \
	--pkgname="${pkgname}" \
	--pkgdesc="${pkgdesc}" \
	--icon="${pkgname}" \
	--exec="${pkgname}" \
	--categories="Utility;Game" \
	--name="Steam Controller Calibration Tool"
}

package() {
	cd "$srcdir/$pkgname-$pkgver"
	install -dm755 "${pkgdir}/usr/lib/${pkgname}"
	cp -a src/ assets/ "${pkgdir}/usr/lib/${pkgname}/"

	install -dm755 "${pkgdir}/usr/bin"
	cat >>"${pkgdir}/usr/bin/${pkgname}"<<-EOF
#!/usr/bin/env sh
cd "/usr/lib/${pkgname}" || exit
SDL_DISABLE_METADATA=1 SDL_BINARY_PATH=/usr/lib PYTHONPATH=. python src/gui_entry.py "\${@}"
EOF
	chmod 755 "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 assets/android-chrome-512x512.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"
	install -Dm644 "$srcdir/${pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"

}
