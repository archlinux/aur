# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=terraform-provider-alicloud-bin
pkgver=2.4.0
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
sha256sums_aarch64=('43b75855df565a4edd6996b4b77dec042ecf6d4f5d8e6d61b5609ad308d6c5ee')
sha256sums_armv7h=('7895b5c59e051cc24df39a5fcd156ba1325d126eb1df6a65ae46dc26b0ee8d57')
sha256sums_i686=('aca504f63ea7eaea2c937384afce996c7734541878f38c50b625251eebb00489')
sha256sums_x86_64=('afa5ceccde9a6360f4b9efb60a37e3fd6ab7ccd031ed7c0e95c408496e7c3161')
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}_v${pkgver}" "${pkgdir}/usr/bin/${pkgname%-bin}"
}