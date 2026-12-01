# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cocoon-bin
pkgver=0.8.2
pkgrel=1
pkgdesc="Lightweight microVM engine built on Cloud Hypervisor"
arch=('x86_64' 'aarch64')
url="https://github.com/cocoonstack/cocoon"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cocoon_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cocoon_Linux_arm64.tar.gz")
sha256sums_x86_64=('33bd5f4cb317601f09a64850a55932a3a48c3aceb6f350bd4937e1ae5189c7d3')
sha256sums_aarch64=('267d8f8de39bd11808979f8dcedb685e6101c39e404ea1c2e6f0b790fdb8e8c9')

package() {
  install -Dm755 "cocoon" "${pkgdir}/usr/bin/cocoon"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
