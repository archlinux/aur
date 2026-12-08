# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=skill-up-bin
pkgver=0.17.0
pkgrel=1
pkgdesc="Evaluate AI agent skills and environments"
arch=('x86_64' 'aarch64')
url="https://github.com/alibaba/skill-up"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/skill-up_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/skill-up_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('efcf794f31fef31acfd28ed1ad7d5e9b93f0b55365860de20f2b17507aaf5e95')
sha256sums_aarch64=('c5f00df9c53bf744b77bb4801f8ce0e10b6c8ba21fc8c91f008c5d5c850fde5b')

package() {
  install -Dm755 "skill-up" "${pkgdir}/usr/bin/skill-up"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
