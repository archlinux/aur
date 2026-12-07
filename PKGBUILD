# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=trzsz-bin
pkgver=1.2.1
pkgrel=1
pkgdesc="The go version of trzsz, makes all terminals that support local shell to support trzsz ( trz / tsz ).(Prebuilt version)"
arch=(
	'aarch64'
	'armv7h'
	'i686'
	'x86_64'
)
url="https://trzsz.github.io/go"
_ghurl="https://github.com/trzsz/trzsz-go"
license=("MIT")
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/trzsz/trzsz-go/v${pkgver}/LICENSE")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.gz::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_linux_aarch64.tar.gz")
source_armv7h=("${pkgname%-bin}-${pkgver}-armv7h.tar.gz::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_linux_armv7.tar.gz")
source_i686=("${pkgname%-bin}-${pkgver}-i686.tar.gz::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_linux_i386.tar.gz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.gz::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_linux_x86_64.tar.gz")
sha256sums=('30fbfa725e8534e0f14891463caa18acf797242ed834801b74d2fdb8476b7eda')
sha256sums_aarch64=('c8f2be073f33d50b2f8cc4a9425128bedec32347f36ca83879429945644fbbee')
sha256sums_armv7h=('874f451d4c6eab9f9d0857bb453ceb5f471cc4f90dfa95397dd8c0b0244008ef')
sha256sums_i686=('de280107e368f1b8ed3195e52e09cc6fb950cea6837fc20757dd0abb36ed4996')
sha256sums_x86_64=('a22fbde0060bf79b801d753e5afa62db11d65332ac44110ffcd3618acdb26c6f')
_get_app_dir() {
	local _d
	while read -r _d; do
		[[ -x "${_d}/trz" && -x "${_d}/tsz" ]] && { printf '%s\n' "${_d}"; return 0; }
	done < <(find "${srcdir}" -type f -name "${pkgname%-bin}" -perm -u+x -printf '%h\n' 2>/dev/null)
}
package() {
	install -Dm755 "$(_get_app_dir)/"* -t "${pkgdir}/usr/bin"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}