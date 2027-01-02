# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=iamlive-bin
pkgver=1.1.29
pkgrel=1
pkgdesc="Generate IAM policies from AWS, Azure or GCP calls"
arch=('x86_64' 'aarch64')
url="https://github.com/iann0036/iamlive"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/iamlive_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/iamlive_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('ab3710aa351b203a4d09ac65d54da29e0032606a03a56993826acdae99db2ce2')
sha256sums_aarch64=('cee55c745a55025008477e29738a937df456a88633b4cc9dcff81f7544801070')

package() {
  install -Dm755 "iamlive" "${pkgdir}/usr/bin/iamlive"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
