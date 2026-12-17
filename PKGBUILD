# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=imagenormalizer-bin
_pkgname=ImageNormalizer
pkgver=1.2026.12.16
pkgrel=1
pkgdesc="A cross-platform command-line batch-processing tool that resizes and compresses images."
arch=(
	'aarch64'
	'x86_64'
)
url="https://github.com/mihnea-radulescu/imagenormalizer"
license=(
	"Apache-2.0"
)
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
options=(
	'!strip'
	'staticlibs'
)
depends=(
	'dotnet-runtime>=11'
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.gz::${url}/releases/download/${pkgver}/${_pkgname}_Linux_arm64.tar.gz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.gz::${url}/releases/download/${pkgver}/${_pkgname}_Linux_x64.tar.gz")
sha256sums_aarch64=('745ad4b90d1e57b30a9f793a27c70500a2f35a97dd05b156819fad387c53c4f7')
sha256sums_x86_64=('a1e56e0cebb8b733e134783c41969324ab79e858cde8cf2d864d43cc12b1d2de')
_get_app_dir() {
	find "${srcdir}" -type f -name "${_pkgname}" -executable -printf '%h\n' -quit 2>/dev/null
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${_app_dir}/${_pkgname}" -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	install -Dm644 "${_app_dir}"/Magick.Native-Q8-*.dll.so -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/bin"
	ln -s "/usr/lib/${pkgname%-bin}/${_pkgname}" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm644 "${_app_dir}/Magick.NET-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}