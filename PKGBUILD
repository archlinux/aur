# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cctop-bin
pkgver=0.9.2
pkgrel=1
pkgdesc="Live top-style monitor for Claude Code sessions"
arch=('x86_64' 'aarch64')
url="https://github.com/stefanprodan/cctop"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cctop_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cctop_linux_arm64.tar.gz")
sha256sums_x86_64=('e9f106efbb7756d173251f1ceaf95e7d1983a01c2ec66c9e798b6b7541c8328f')
sha256sums_aarch64=('07ad142837063af23699b44a2881d8487d2338dc1051cc01efad9edf44c288fc')

package() {
  install -Dm755 "cctop" "${pkgdir}/usr/bin/cctop"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
