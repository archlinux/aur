# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=goodlink-bin
_pkgname=GoodLink
pkgver=3.9.1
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
sha256sums_aarch64=('be96aea28e756510a602e16644f7ea4893fa2ee00639014811f6042cab2d48a9')
sha256sums_armv7h=('de5d54af0c1b74ea15a77df53c7a5e69a3ba8bcaad366263c4f754acb52db29a')
sha256sums_i686=('c3ac25783ed495b9c5fe70a953c16ec37e6380bbeab9a9b7707ccbb2fe5459fd')
sha256sums_x86_64=('d1279e6bd8370e63f383c8f9c25092fb44aa5adeb8e1d4ab73a3cb3eb6a38b18')
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}-linux-"* "${pkgdir}/usr/bin/${pkgname%-bin}"
}