# Maintainer: xifan <xifan2333@gmail.com>
pkgname=wlrec-bin
_pkgname=wlrec
pkgver=0.1.0
pkgrel=1
pkgdesc="Zero-copy Wayland screen recorder with camera and cursor trajectory sidecar"
arch=('x86_64')
url="https://github.com/xifan2333/wlrec"
license=('GPL-3.0-only')
depends=('wayland' 'ffmpeg' 'libpulse' 'libdrm' 'libva' 'mesa')
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-git")
options=(!strip)
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/xifan2333/wlrec/releases/download/v0.1.0/wlrec-0.1.0-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('3bae6489dbc480aea0eadf2cea641c9f98f3bdfe01e8927bfb7d4b6e8c0fcbc8')

package() {
	cd "${srcdir}/wlrec-${pkgver}-x86_64-unknown-linux-gnu"

	install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
	if [[ -f README.md ]]; then
		install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
	fi
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
