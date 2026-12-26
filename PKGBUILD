# Maintainer: Uyanide <pywang0608@foxmail.com>

pkgname=vinylfox-bin
_pkgname="${pkgname%-bin}"
pkgver=0.2.0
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
	"alsa-lib"
	"glibc"
	"hicolor-icon-theme"
	"libgcc"
	"libpipewire"
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}" "${_pkgname}-git")
source=("${_pkgname}-${pkgver}-src.tar.gz::${url}/archive/refs/tags/${_tag}.tar.gz")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.zip::${url}/releases/download/${_tag}/${_pkgname}-${_tag}-x86_64-unknown-linux-gnu.tar.gz")
sha512sums=('33eb80265ab11887f6471b45976122c163c5ac9fd083aa28b3249cf96675520abb78ca05e12215f47312e898be50a1c82c825d242d340f8cb378aa2451393e81')
sha512sums_x86_64=('4ef05c084a250845d7988be46cf02402d441db4f791c6902ee197f3ad01d34c8e77c4906a051ee007ca7eb7b0304c7512280c93dd8fb3ef79a8d0fa7832b9231')

check() {
	! LC_ALL=C ldd -r "${_arcdir}/${_pkgname}" | grep -E "not found|undefined symbol"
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
	install -Dm644 "${_srcdir}/assets/${_pkgname}.service" \
		-t "${pkgdir}/etc/systemd/user"
}
