# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agent-monitor-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Read-only terminal monitor for running AI coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/danielfnfaria/agent-manager"
license=('MIT')
depends=('glibc' 'libgcc' 'sqlite')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agent-monitor-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agent-monitor-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('aeaa9fc6288987766818643e00dbe5232ea995cfdd9a8bdf4d1e7bbb56460e43')
sha256sums_aarch64=('5faeef8728cd13b1b0344dd0e7507702c9e69d290bd9b9898dce35abed38941f')

package() {
  cd "agent-monitor-${CARCH}-unknown-linux-gnu"
  install -Dm755 "agent-monitor" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
