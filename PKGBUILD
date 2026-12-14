# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=apexo-code-bin
pkgver=1.3.3
pkgrel=1
pkgdesc="General-purpose terminal coding agent"
arch=('x86_64' 'aarch64')
url="https://github.com/cluster1900/apexo-code"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/cluster1900/apexo-code/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/apexo-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/apexo-linux-arm64.tar.gz")
sha256sums=('625f0f619133f89bbbb2abe37369613dfa1885eba1e50d02170deb62bb42cb6b')
sha256sums_x86_64=('9543be38bcbce9cfb8c5120800e54fb88a6c68ab918fe850c2cceff9b1c27dcb')
sha256sums_aarch64=('0f617b951ef3f2480f91b984d3653ef297d06cadac524c4c6762a7dda1e3cdb8')

package() {
  install -Dm755 "./apexo" "${pkgdir}/usr/bin/apexo"
  install -Dm755 "./apexo-workflow-script" "${pkgdir}/usr/bin/apexo-workflow-script"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
