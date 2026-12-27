# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: pml68 <contact at pml68 dot dev>
# Maintainer: tpaau <tpaau-17db@tutamail.com>

pkgname=chilen-bin
pkgver=1.0.1
pkgrel=1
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
b2sums=('eee011b27083a89836b89ff422ec5da2c4a9c41b51f98e5cd881464cb55cf9dc75dbc9e48bbe4e6111690b74672ac4e30916eb50319f55ea500e7c87612926ff')

package() {
	cd "${srcdir}"

	cp -a "chilen-${pkgver}-linux-x86_64" "${pkgdir}/usr"
	install -Dm644 "${pkgdir}/usr/share/doc/chilen/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname%-bin}/LICENSE"
}
