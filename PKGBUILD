# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: pml68 <contact at pml68 dot dev>
# Maintainer: tpaau <tpaau-17db@tutamail.com>

pkgname=chilen-bin
pkgver=1.0.0
pkgrel=2
pkgdesc="Fully offline, blazingly fast music player for your library"
arch=(x86_64)
url="https://github.com/Chilen-dev/chilen"
license=('GPL-3.0-or-later')
depends=(
	wayland
	libxkbcommon
	alsa-lib
	glibc
	libgcc
	hicolor-icon-theme
)
provides=(chilen)
conflicts=(chilen)
source=("${url}/releases/download/v${pkgver}/chilen-${pkgver}-linux-x86_64.tar.xz")
b2sums=('3d43fdf0a9cb35686e93013ad7bbff1d859024791d170165dcf78c8a579d1302301d54fc62204f5a685a240060f15a1a63e8a17bd8df1cab2a1661ef22731589')

package() {
	cd "${srcdir}"

	cp -a "chilen-${pkgver}-linux-x86_64" "${pkgdir}/usr"
	install -Dm644 "${pkgdir}/usr/share/doc/chilen/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname%-bin}/LICENSE"
}
