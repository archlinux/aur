# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=certgraph-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="OSINT tool that crawls the graph of certificate alternate names"
arch=('x86_64' 'aarch64')
url="https://github.com/lanrat/certgraph"
license=('GPL-2.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/certgraph_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/certgraph_linux_arm64.tar.gz")
sha256sums_x86_64=('57d30122ae7e54668dc48d2577d06225af2bc340437604a6e4aba0715f4d1e29')
sha256sums_aarch64=('64a75668ed18a3c6bb35db6d70355d71a91c5bfffd565890a04ed0ed4773f834')

package() {
  install -Dm755 "certgraph" "${pkgdir}/usr/bin/certgraph"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
