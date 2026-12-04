# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ez-ipam-bin
pkgver=0.3.3
pkgrel=1
pkgdesc="TUI IPAM - subnets calculator"
arch=('x86_64' 'aarch64')
url="https://github.com/plumber-cd/ez-ipam"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ez-ipam_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ez-ipam_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('bed9f043b5adf363d5bb804e975345765f34146e15d16d2fec738f216c5ebcd3')
sha256sums_aarch64=('0aca84bda38fcd22f9d228a23af43948da5057aa66b9a541769234e30d8d8f66')

package() {
  install -Dm755 "ez-ipam" "${pkgdir}/usr/bin/ez-ipam"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
