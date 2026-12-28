# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mnemon-bin
pkgver=1.0.1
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
sha256sums_x86_64=('123a63ebea23a6df858c40d65c0bf082bbfd26c05018d0eb6a631addc9e524fd')
sha256sums_aarch64=('eea5cd4630aab78bd069f15596681991b63520b29f82d0cfb5f124d076c27af3')

package() {
  install -Dm755 "mnemon" "${pkgdir}/usr/bin/mnemon"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE.memory-agent" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE.v8" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
