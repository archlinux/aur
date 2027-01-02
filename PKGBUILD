# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=certs-maker-bin
pkgver=3.8.6
pkgrel=1
pkgdesc="Generate self-signed TLS certificates or a local CA with signed certificates"
arch=('x86_64' 'aarch64')
url="https://github.com/soulteary/certs-maker"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/certs-maker_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/certs-maker_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('3adfad6574fc6d989fe9058e917d4b5f569548e68ffeebfe8341474e6e7f095e')
sha256sums_aarch64=('c67ca1cb91585af3db57aaba00b6d6c3b20120651a023f06fc1cb160d38cf9ce')

package() {
  install -Dm755 "certs-maker" "${pkgdir}/usr/bin/certs-maker"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
