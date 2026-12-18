# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cocoon-bin
pkgver=0.8.3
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
sha256sums_x86_64=('073aa552b6d1b402d9b34343ff84ded9ebb100650db5fd0b0980215fc6fc8bbd')
sha256sums_aarch64=('7d7da1cd81864e52653825697fbcb242906a4a6e1bcc22a23f97fddce77e08ac')

package() {
  install -Dm755 "cocoon" "${pkgdir}/usr/bin/cocoon"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
