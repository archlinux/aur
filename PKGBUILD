# Maintainer: Uyanide <pywang0608@foxmail.com>

pkgname=vinylfox-bin
_pkgname="${pkgname%-bin}"
pkgver=0.1.1
pkgrel=2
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
sha512sums=('e96fae9910f759b1e854dba0fe324de9a34666ce492d7e27d1366f719c908c2d24bafdeb462b3e7a5e3aa1cbf189d125bca5a24839af75ac1b0663d9447d7572')
sha512sums_x86_64=('398ef3637e4cf25d4f2e0e5a89efc1cad94a7d86fc41657ae86fb849ed1a8f8fbfe4183d2cd2678af1169ed62bc6da60dd2a508a7419f0831458ca8d4f64d410')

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
