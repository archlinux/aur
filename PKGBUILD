# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pipewright-bin
pkgver=2.9.0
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
sha256sums_x86_64=('001f677e0f9cbbbd2af129c41d7d4c2eb91398a4bdc043e84794b68678e4abc5')
sha256sums_aarch64=('0e397163fcca2ddfa4edb09434198b30a42b12eab171d7daec25a8a5015d0fd0')

package() {
  install -Dm755 "pipewright" "${pkgdir}/usr/bin/pipewright"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
