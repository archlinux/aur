# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=flowscope-bin
pkgver=0.10.3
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
sha256sums_x86_64=('d7642ef94e5289a4425f9114ab8d98c88baa6a2a24d0ac8836c1f2ecc9f17e55')
sha256sums_aarch64=('9d833620516b1326d9fcf3782a130789d3ad48cdb4fa9c78e98fb55e21af74c5')

package() {
  install -Dm755 "flowscope" "${pkgdir}/usr/bin/flowscope"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
