# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bank-vaults-bin
pkgver=1.34.0
pkgrel=1
pkgdesc="A Vault swiss-army knife: A CLI tool to init, unseal and configure Vault (auth methods, secret engines)"
arch=('x86_64' 'aarch64')
url="https://github.com/bank-vaults/bank-vaults"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/bank-vaults_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/bank-vaults_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('1ab5f133d522e065a234aaf88ff88585761c19fcf2bef8a651f723d4cde6e5c8')
sha256sums_aarch64=('018d50b1a75d5e489437d85a7bc355cb7912af599d7ef51b64c64dbca0a04877')

package() {
  install -Dm755 "template" "${pkgdir}/usr/bin/template"
  install -Dm755 "bank-vaults" "${pkgdir}/usr/bin/bank-vaults"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
