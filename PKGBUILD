# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=eightctl-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Fetch data from and control Eight Sleep pods"
arch=('x86_64' 'aarch64')
url="https://github.com/steipete/eightctl"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/steipete/eightctl/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/eightctl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/eightctl_${pkgver}_linux_arm64.tar.gz")
sha256sums=('62316704df7426e5a79d2827ff8aca36e9abb3a73b8e68557030749ebefec667')
sha256sums_x86_64=('bbbca053f3cf95d15946712e676b0873ca3193b99133d2b11167105bcb222388')
sha256sums_aarch64=('01c56da05c68a167acbf62d4a3b718f1c5b8697b4757332c9a14b690e1ac6ee9')

package() {
  install -Dm755 "./eightctl" "${pkgdir}/usr/bin/eightctl"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
