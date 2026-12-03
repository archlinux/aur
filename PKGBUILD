# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mempool-dumpster-bin
pkgver=1.5.0
pkgrel=1
pkgdesc="Dump mempool transactions to Parquet and CSV"
arch=('x86_64' 'aarch64')
url="https://github.com/flashbots/mempool-dumpster"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mempool-dumpster_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mempool-dumpster_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('cc67be2bfd930d4a8611ee2e3a70d7a0ebbd9040b66f78de11621d5e00bc2d7e')
sha256sums_aarch64=('2a3363836433ae01507614fb008a6d0cb07d817267b3c41f3b4bacc3de1a261b')

package() {
  install -Dm755 "mempool-dumpster" "${pkgdir}/usr/bin/mempool-dumpster"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
