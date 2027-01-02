# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=perles-bin
pkgver=0.9.5
pkgrel=1
pkgdesc="Terminal UI kanban and query tool for Beads issue tracking"
arch=('x86_64' 'aarch64')
url="https://github.com/zjrosen/perles"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/perles_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/perles_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('711ff5b8bbff144976b0771bf8eacd7f15e5cde00d02afd803f00fc3ecae49ae')
sha256sums_aarch64=('3291837f17dbadf0adad21b3f4d4c2cc76e03efcf29eb20225bc3c70df98f834')

package() {
  install -Dm755 "perles" "${pkgdir}/usr/bin/perles"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
