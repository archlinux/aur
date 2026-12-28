# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=flowscope-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Privacy-first SQL lineage engine"
arch=('x86_64' 'aarch64')
url="https://github.com/pondpilot/flowscope"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/flowscope-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/flowscope-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('5a32a90681b90a5afab6da5d71ce979bfbf4cc2185f9642ea394fcf4fd4864e6')
sha256sums_aarch64=('08381a335ad91a29c495125b442d3cdc088fc80978901a820fd8b2c0b396b39f')

package() {
  install -Dm755 "flowscope" "${pkgdir}/usr/bin/flowscope"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
