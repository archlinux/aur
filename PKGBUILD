# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=honeydet-bin
pkgver=1.9.1
pkgrel=1
pkgdesc="Signature-based honeypot detector"
arch=('x86_64' 'aarch64')
url="https://github.com/referefref/honeydet"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/honeydet_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/honeydet_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('515eb9801214c6cee8320bb45bca5917f19b9024374196d2ca0132cc9f550cbf')
sha256sums_aarch64=('462dd9d7ae8bcf680d0eceb9f3de0b5e827a6e93fe227f9e6de8721f762cad24')

package() {
  install -Dm755 "honeydet" "${pkgdir}/usr/bin/honeydet"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
