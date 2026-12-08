# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bomctl-bin
pkgver=0.4.3
pkgrel=1
pkgdesc="Format-agnostic SBOM tooling for fetching, converting and managing SBOMs"
arch=('x86_64' 'aarch64')
url="https://github.com/bomctl/bomctl"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/bomctl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/bomctl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('a43de7db845355146bc52cd6654200e71fdd9e555a45955ed7265967bea5ff35')
sha256sums_aarch64=('f364ee4fdf2d31023132b6a1eb5160295775e464ed52beaffe580f5594a7f5e1')

package() {
  install -Dm755 "bomctl" "${pkgdir}/usr/bin/bomctl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
