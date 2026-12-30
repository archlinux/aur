# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Maintainer: Trevor Facer <trevordf@protonmail.com>
pkgname=aliyun-cli-bin
pkgver=3.7.7
pkgrel=1
pkgdesc=' A cross-platform command-line tool for managing Alibaba Cloud resources through OpenAPI.'
url="https://help.aliyun.com/zh/cli/"
_ghurl="https://github.com/aliyun/aliyun-cli"
arch=(
	'aarch64'
	'x86_64'
)
license=('Apache-2.0')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=(
	"${pkgname%-cli-bin}"
	"${pkgname%-bin}"
)
depends=(
	'glibc>=2.38'
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tgz::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}-linux-${pkgver}-arm64.tgz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tgz::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}-linux-${pkgver}-amd64.tgz")
sha256sums_aarch64=('4ca99a475e561cd5d19f85e5db9fe251860f6db7bcfe21f494043fbcb6041f56')
sha256sums_x86_64=('9eccdb6756e624484e61c719c0e01ae40f1386a193ddd1d91a6da82fb7a09ca2')
package() {
	install -Dm755 "${srcdir}/${pkgname%-cli-bin}" -t "${pkgdir}/usr/bin"
}