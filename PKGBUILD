# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=nginx-ui-bin
_pkgname='Nginx UI'
pkgver=3.1.0
pkgrel=1
pkgdesc="Yet another WebUI for Nginx."
arch=(
	'aarch64'
	'armv7h'
	'i686'
	'x86_64'
)
url="https://nginxui.com/"
_ghurl="https://github.com/0xJacky/nginx-ui"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'nginx'
)
options=(
	'!strip'
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.gz::${_ghurl}/releases/download/v${pkgver//_/-}/${pkgname%-bin}-linux-arm64-v8a.tar.gz")
source_armv7h=("${pkgname%-bin}-${pkgver}-armv7h.tar.gz::${_ghurl}/releases/download/v${pkgver//_/-}/${pkgname%-bin}-linux-arm32-v7a.tar.gz")
source_i686=("${pkgname%-bin}-${pkgver}-i686.tar.gz::${_ghurl}/releases/download/v${pkgver//_/-}/${pkgname%-bin}-linux-32.tar.gz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.gz::${_ghurl}/releases/download/v${pkgver//_/-}/${pkgname%-bin}-linux-64.tar.gz")
sha256sums_aarch64=('5afc8f472f74a620a0f6de9f0e9c21d4fe53e083d476bf6fcad5ebb1cc936bd1')
sha256sums_armv7h=('b6b1e1a5d4c819b8e8299ce187be92045a6b41fbad7fb06f0c102d5390f309fc')
sha256sums_i686=('a0e9ece4213b8d50d1de6d392bf70865345c50b724b4ff0f83f741f8d03831ee')
sha256sums_x86_64=('1aa0967ec61768b850e8bc218606545d6adb6192aceabc6b2d92362d2ca71ec1')
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}" -t "${pkgdir}/usr/bin"
	install -Dm644 "${srcdir}/README"* -t "${pkgdir}/usr/share/docs/${pkgname%-bin}"
}