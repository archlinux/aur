# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pipewright-bin
pkgver=2.7.0
pkgrel=1
pkgdesc="Self-hosted CI/CD, deployment and ops platform in one binary"
arch=('x86_64' 'aarch64')
url="https://github.com/huangchengsir/pipewright"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pipewright_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pipewright_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('9958923b91a7fb6bedb314ddcf0460816dfe30066d195eab96d5f7824ee05670')
sha256sums_aarch64=('8fdff7f5fee17609be2183038254c00cab05f11cca0e0cd2418eb96a6485546a')

package() {
  install -Dm755 "pipewright" "${pkgdir}/usr/bin/pipewright"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
