# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=eightctl-bin
pkgver=0.3.1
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
sha256sums_x86_64=('f2a58367b8b3e7a9555fa0456d2edac05f756c8cfbcf68bd3f82a885419207ae')
sha256sums_aarch64=('f5e8782f6177b1f610469b649a355ecdb2af712b3951c66c22c587419100fae3')

package() {
  install -Dm755 "./eightctl" "${pkgdir}/usr/bin/eightctl"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
