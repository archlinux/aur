# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=trzsz-bin
pkgver=1.2.2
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
sha256sums_aarch64=('7e8f4f0a9d49356bafb78934a02d91bb21c2453bd16f19397d216c2b52822628')
sha256sums_armv7h=('3f33f36767bef4f8cb95032baf2977e13996c80bbb46761acc75e9c380df1967')
sha256sums_i686=('ad01206ba92be24cb597fda43d77a90d51b3814b2a0bb16fe234a5fa842a5206')
sha256sums_x86_64=('2369e36657ffb729ef126fded5f96a09aaa1baab9df63d78f5131159391f7bdc')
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