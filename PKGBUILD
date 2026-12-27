# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: pml68 <contact at pml68 dot dev>
# Maintainer: tpaau <tpaau-17db@tutamail.com>

pkgname=chilen-bin
pkgver=1.0.2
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
b2sums=('c53bd644f7e7e7ff87dd3fa994826be93debbb5d5b30e9de8e44e028b2a1362342618c5ce995f3dcc84a2081260b89679e1276c6fc2197c93fb90ba745ae790a')

package() {
	cd "${srcdir}"

	cp -a "chilen-${pkgver}-linux-x86_64" "${pkgdir}/usr"
	install -Dm644 "${pkgdir}/usr/share/doc/chilen/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname%-bin}/LICENSE"
}
