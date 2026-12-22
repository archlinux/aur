# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cocoon-bin
pkgver=0.8.4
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
sha256sums_x86_64=('f1c94cb3e1f783814401107f49d3634e9295b4ed5226124914ccbaff37697693')
sha256sums_aarch64=('6b023f89300325c07c9ea106c9988859d377e8fee1c3c9d474a4e453487b4f5b')

package() {
  install -Dm755 "cocoon" "${pkgdir}/usr/bin/cocoon"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
