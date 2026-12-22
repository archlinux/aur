# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=seq-db-bin
pkgver=0.86.0
pkgrel=1
pkgdesc="Scalable, high-performance log storage and query database"
arch=('x86_64' 'aarch64')
url="https://github.com/ozontech/seq-db"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/seq-db_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/seq-db_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('4965412d4a8d55a3a0f1d1762bac3e5b20814c90880eb43696414617a12fbd31')
sha256sums_aarch64=('a767675487cdca26fd305f583c5f1f112fa03e6f22fb7de7ad72cb0512b4c099')

package() {
  install -Dm755 "seq-db" "${pkgdir}/usr/bin/seq-db"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
