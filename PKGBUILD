# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mnemon-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="Persistent graph-based memory for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/mnemon-dev/mnemon"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mnemon_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mnemon_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('e07d1ac4b6f6d91d3d93f43ae9858aba52c3032389bf8bccfafd89ffe579fc4d')
sha256sums_aarch64=('862332171c1b6442cc76c99f73a0da3010401d002408a7f83f010e6ddff9ff1c')

package() {
  install -Dm755 "mnemon" "${pkgdir}/usr/bin/mnemon"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE.memory-agent" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE.v8" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
