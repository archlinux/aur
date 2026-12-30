# Maintainer: Uyanide <pywang0608@foxmail.com>

pkgname=vinylfox-bin
_pkgname="${pkgname%-bin}"
pkgver=0.2.1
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
sha512sums=('05d566260bcc601f065bfe23b66baf33a2cfc1343c8137be51aa91620b72e11b07f89284c48a0c955a5e828d5793147cf67acdf3fea765796a7fdc8231e571a7')
sha512sums_x86_64=('0d014f87d46867168c4a33acbde408966f68c8154685f2f58d68643f55cd1032d113328d640619c54413cd8a3beed3b085045a130f6146b86bd8295cbfd0cfe1')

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
