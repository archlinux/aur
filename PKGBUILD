# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pipewright-bin
pkgver=2.7.1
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
sha256sums_x86_64=('3007821a5b03add2aec855c025ae2b7b836a8ce8aa7b5a8ffb5521031bd30cbe')
sha256sums_aarch64=('5e9c5f4154461b8a2d76895d909b183e147cecdfbb4463460c9db93c762546e2')

package() {
  install -Dm755 "pipewright" "${pkgdir}/usr/bin/pipewright"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
