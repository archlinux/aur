# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=g10k-bin
pkgver=0.12.0
pkgrel=1
pkgdesc="Fast r10k replacement for deploying Puppet environments and modules"
arch=('x86_64' 'aarch64')
url="https://github.com/xorpaul/g10k"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/xorpaul/g10k/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/g10k_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/g10k_${pkgver}_linux_arm64.tar.gz")
sha256sums=('b40930bbcf80744c86c46a12bc9da056641d722716c378f5659b9e555ef833e1')
sha256sums_x86_64=('3b7fadc28a3b3dc93ecc678556d701f1cbfa804a4b6ee099de948f2eecb7c591')
sha256sums_aarch64=('fb1b9dd85737a4cd8351017e8815ed62659ef4d834fae5d562f7bbadc30a7b49')

package() {
  install -Dm755 "g10k" "${pkgdir}/usr/bin/g10k"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
