# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tfstate-lookup-bin
pkgver=1.12.3
pkgrel=1
pkgdesc="Look up resource attributes in Terraform state"
arch=('x86_64' 'aarch64')
url="https://github.com/fujiwara/tfstate-lookup"
license=('MPL-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tfstate-lookup_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tfstate-lookup_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('9c0098ad109f2b65ad96fdc2f5483aa589cf6cfe6c070d7c212209f2389fbe25')
sha256sums_aarch64=('3eb5074918c4a6d6701be3e74af9d2a93d763bde6cbef7f2f6fa7fd655986efd')

package() {
  install -Dm755 "tfstate-lookup" "${pkgdir}/usr/bin/tfstate-lookup"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
