# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=swarmcli-bin
pkgver=2.7.0
pkgrel=1
pkgdesc="A terminal UI for Docker Swarm that makes cluster state easier to see, understand, and reason about"
arch=('x86_64' 'aarch64')
url="https://github.com/eldara-tech/swarmcli"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/swarmcli_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/swarmcli_Linux_arm64.tar.gz")
sha256sums_x86_64=('9fc83deb757ba996359af786456a6860453835b3ac49d26e4ffa1916b160d3ee')
sha256sums_aarch64=('f549f33def8ed8ce1e1b09101de0faffc80093cdb5eee310cdbcb801d9ea8755')

package() {
  install -Dm755 "swarmcli" "${pkgdir}/usr/bin/swarmcli"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
