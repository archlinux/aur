# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
pkgname=steam-controller-calibration-git
pkgver=1.2.0.r1.g1136cdb
pkgrel=1
pkgdesc="Steam Controller Sticks Calibration Tool"
arch=('any')
url="https://github.com/omltcat/steam-controller-calibration"
license=('AGPL-3.0-or-later')
provides=("${pkgname::-4}")
conflicts=("${pkgname::-4}")
depends=('python' 'python-pysdl3' 'sdl3' 'hicolor-icon-theme' 'bash')
makedepends=('gendesk' 'git')
source=("${pkgname::-4}::git+$url.git")
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/${pkgname::-4}"
	git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/v//'
}

prepare() {
	cd "$srcdir"
	gendesk -n \
	-f \
	--pkgname="${pkgname::-4}" \
	--pkgdesc="${pkgdesc}" \
	--icon="${pkgname::-4}" \
	--exec="${pkgname::-4}" \
	--categories="Utility;Game" \
	--name="Steam Controller Calibration Tool"

	sed -i "s/VERSION .*/VERSION = '${pkgver}'/" ${pkgname::-4}/src/gui.py
}

package() {
	cd "$srcdir/${pkgname::-4}"
	install -dm755 "${pkgdir}/usr/lib/${pkgname::-4}"
	cp -a src/ assets/ "${pkgdir}/usr/lib/${pkgname::-4}/"

	install -dm755 "${pkgdir}/usr/bin"
	cat >>"${pkgdir}/usr/bin/${pkgname::-4}"<<-EOF
#!/usr/bin/env sh
cd "/usr/lib/${pkgname::-4}" || exit
SDL_DISABLE_METADATA=1 SDL_BINARY_PATH=/usr/lib PYTHONPATH=. python src/gui_entry.py "\${@}"
EOF
	chmod 755 "${pkgdir}/usr/bin/${pkgname::-4}"
	install -Dm644 assets/android-chrome-512x512.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname::-4}.png"
	install -Dm644 "$srcdir/${pkgname::-4}.desktop" "${pkgdir}/usr/share/applications/${pkgname::-4}.desktop"

}
