# Maintainer: Uyanide <pywang0608@foxmail.com>

pkgname=vinylfox-bin
_pkgname="${pkgname%-bin}"
pkgver=0.1.2
pkgrel=1
_tag="v${pkgver}"
_srcdir="${_pkgname}-${pkgver}"
_arcdir="${_pkgname}-${_tag}-${CARCH}-unknown-linux-gnu"
pkgdesc="现代化的 TUI 本地曲库和第三方流媒体播放器, 支持网易云音乐"
arch=("x86_64")
url="https://github.com/Uyanide/vinylfox"
license=("Apache-2.0")
options=(!debug)
depends=(
	"glibc"
	"hicolor-icon-theme"
	"libgcc"
	"libpipewire"
	"alsa-lib"
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}" "${_pkgname}-git")
source=("${_pkgname}-${pkgver}-src.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.zip::${url}/releases/download/${_tag}/${_pkgname}-${_tag}-x86_64-unknown-linux-gnu.tar.gz")
sha512sums=('8dc1cd02e8b9bd5b5d17e0de7a5b03b667a82fa97155c8c7100412e814e0b72a2524f1ad2fd11d0be9b2efea354d17ac4494bafd65e02b35f00c1af7db91b67a')
sha512sums_x86_64=('d8845f62e1e373d8cbb8a129c7566e23ea68da779fcf717c311887e60c88621831478451ab5a0c0460026340369b1da94d7649dc5fa2256b6435cc72a3dbd941')

check() {
	mkdir -p "${pkgver}-runtime/config"
	mkdir -p "${pkgver}-runtime/data"
	"${_arcdir}/${_pkgname}" --help \
	    --config-dir "${pkgver}-runtime/config" \
	    --data-dir "${pkgver}-runtime/data" >/dev/null
}

package() {
	install -Dm755 "${_arcdir}/${_pkgname}" \
	    -t "${pkgdir}/usr/bin"
	install -Dm644 "${_srcdir}/LICENSE" \
		-t "${pkgdir}/usr/share/licenses/${_pkgname}"
	install -Dm644 "${_arcdir}/THIRD-PARTY-NOTICES.txt" \
	    -t "${pkgdir}/usr/share/licenses/${_pkgname}"
	install -Dm644 "${_srcdir}/assets/icon/icon-16.png" \
		"${pkgdir}/usr/share/icons/hicolor/16x16/apps/${_pkgname}.png"
	install -Dm644 "${_srcdir}/assets/icon/icon-32.png" \
		"${pkgdir}/usr/share/icons/hicolor/32x32/apps/${_pkgname}.png"
	install -Dm644 "${_srcdir}/assets/icon/icon.svg" \
		"${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_pkgname}.svg"
	install -Dm644 "${_srcdir}/assets/${_pkgname}.desktop" \
		-t "${pkgdir}/usr/share/applications"
}
