# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pipewright-bin
pkgver=2.8.0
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
sha256sums_x86_64=('94044a635fff4659431120e44939219f691ae690f7ac97b4949942de93efb207')
sha256sums_aarch64=('97497be7ed57863d64ba280a64c05ec0585bea1f2dffad31c9740f9a5d531877')

package() {
  install -Dm755 "pipewright" "${pkgdir}/usr/bin/pipewright"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
