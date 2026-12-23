# Maintainer: Uyanide <pywang0608@foxmail.com>

pkgname=vinylfox-bin
_pkgname="${pkgname%-bin}"
pkgver=0.1.4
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
sha512sums=('4c1a1cdc40c815ed99bd2213e18c61b7144eeafbbe481b6f9587bc7c3a361cf160f573ad5d2639ed52f5a4d6cc76b408edde6153890461d2a66abcd7fafb8ed2')
sha512sums_x86_64=('019a64d297948503feefab85d72668ebedf0791fe8cfd75e64dae2dfa1b2bd6a63628c375da02349650a4d06fa99d79e285d2b81dc64d2e38a0ad3715fa2a4c3')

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
}
