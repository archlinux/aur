# Maintainer: xifan <xifan2333@gmail.com>
pkgname=paddy-bin
_pkgname=paddy
pkgver=0.1.3
pkgrel=1
pkgdesc="A River 0.4+ dynamic tiling Wayland window manager written in Zig with shell-scriptable layouts"
arch=('x86_64')
url="https://github.com/xifan2333/paddy"
license=('GPL-3.0-only')
depends=('river' 'wayland' 'libxkbcommon')
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-git")
options=(!strip)
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/xifan2333/paddy/releases/download/v0.1.3/paddy-0.1.3-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('3c66f5160d643a497628bfe784705ae427ab79a871a2d0d751a43acf67dd5634')

package() {
	cd "${srcdir}/paddy-${pkgver}-x86_64-unknown-linux-gnu"

	install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
	if [[ -f paddy-thumbs ]]; then
		install -Dm755 paddy-thumbs "${pkgdir}/usr/bin/paddy-thumbs"
	fi
	if [[ -f examples/paddy.desktop ]]; then
		install -Dm644 examples/paddy.desktop "${pkgdir}/usr/share/wayland-sessions/paddy.desktop"
	fi
	if [[ -f examples/init ]]; then
		install -Dm644 examples/init "${pkgdir}/usr/share/doc/${_pkgname}/examples/init"
	fi
	if [[ -f examples/paddy-overview ]]; then
		install -Dm755 examples/paddy-overview "${pkgdir}/usr/share/doc/${_pkgname}/examples/paddy-overview"
	fi
	install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
