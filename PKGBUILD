# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=terralist-bin
pkgver=0.11.5
pkgrel=1
pkgdesc="Private Terraform registry for modules and providers"
arch=('x86_64' 'aarch64')
url="https://github.com/terralist/terralist"
license=('MPL-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/terralist/terralist/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/terralist_linux_amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/terralist_linux_arm64.zip")
sha256sums=('1f256ecad192880510e84ad60474eab7589218784b9a50bc7ceee34c2b91f1d5')
sha256sums_x86_64=('af66a37320e02317e502c21a39b4f7f38a19ddbe77ad6c82ef9564a3eb3a8c46')
sha256sums_aarch64=('ee0c0e1ce789dfee6225e4ba2ca60572bfd7991c07256d788d1c9790f3a50a37')

package() {
  install -Dm755 "terralist" "${pkgdir}/usr/bin/terralist"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
