# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=terraform-provider-alicloud-bin
pkgver=2.6.0
pkgrel=1
pkgdesc="Terraform AliCloud provider."
arch=(
	'aarch64'
	'armv7h'
	'i686'
	'x86_64'
)
url="https://www.terraform.io/docs/providers/alicloud/"
_ghurl="https://github.com/aliyun/terraform-provider-alicloud"
license=('MPL-2.0')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=('terraform')
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.zip::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_linux_arm64.zip")
source_armv7h=("${pkgname%-bin}-${pkgver}-armv7h.zip::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_linux_arm.zip")
source_i686=("${pkgname%-bin}-${pkgver}-i686.zip::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_linux_386.zip")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.zip::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_linux_amd64.zip")
sha256sums_aarch64=('a1ba015366a5928066e8b0e461aa8f3674755b3dbddd0fda14101d27a1551ae8')
sha256sums_armv7h=('24778535e9e5a5e17012a292b003620850b5924d82c4e99671fcb0f21bbef8a8')
sha256sums_i686=('33935bfe0e4f4bebee9bff9230eb45a6e8fb7ee9eafc7180ff0277a40891e48e')
sha256sums_x86_64=('4389141b317b5b713b05c8f735793c5763c8f05f5e569d0b1732f01f37686940')
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}_v${pkgver}" "${pkgdir}/usr/bin/${pkgname%-bin}"
}