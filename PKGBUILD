# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=goodlink-bin
_pkgname=GoodLink
pkgver=3.8.7
pkgrel=1
pkgdesc="The simplest, zero-cost intranet penetration in the whole network, a single command directly connects any two hosts on the Internet."
arch=(
	'aarch64'
	'armv7h'
	'i686'
	'x86_64'
)
url="https://gitee.com/konyshe/goodlink"
license=('Apache-2.0')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=()
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.zip::${url}/releases/download/v${pkgver}/${pkgname%-bin}-linux-arm64.zip")
source_armv7h=("${pkgname%-bin}-${pkgver}-armv7h.zip::${url}/releases/download/v${pkgver}/${pkgname%-bin}-linux-arm.zip")
source_i686=("${pkgname%-bin}-${pkgver}-i686.zip::${url}/releases/download/v${pkgver}/${pkgname%-bin}-linux-386.zip")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.zip::${url}/releases/download/v${pkgver}/${pkgname%-bin}-linux-amd64.zip")
sha256sums_aarch64=('16b6c64584738ca5eb033182110a2156ecb4fb8904e26b4adcdc870e06e9b31c')
sha256sums_armv7h=('1b686765017e69f4928c94740bd2cc23c18a026f0015e8b9b26b8604224ed9d9')
sha256sums_i686=('78a4323a854191d8ec0fe60a7b172001240c00803c8eac5ce3ccc089330e60ac')
sha256sums_x86_64=('f3047167ebee4195b2753cf38ca30aeb83911c13f769ab64dad86a6174c13842')
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}-linux-"* "${pkgdir}/usr/bin/${pkgname%-bin}"
}