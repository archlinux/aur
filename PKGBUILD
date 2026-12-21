# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tfstate-lookup-bin
pkgver=1.14.0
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
sha256sums_x86_64=('3deb0ee575fbdfce7547db7d8cbfc861b9d82e92c8e669c41c44a64674894edd')
sha256sums_aarch64=('d7ad8a56e407f504c751ff57f87e846b76ffd781b2aafbb416e6873c084b7c17')

package() {
  install -Dm755 "tfstate-lookup" "${pkgdir}/usr/bin/tfstate-lookup"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
