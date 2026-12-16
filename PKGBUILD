# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=apexo-code-bin
pkgver=1.3.7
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
sha256sums_x86_64=('c30d696f62b5281ef90a74fafa19b37c65275ed1f8d9fe2decdf37b8a614b160')
sha256sums_aarch64=('c6e9e329a66910ff3805dd1148c70926965343b201cfa8812e2f48ea3caa8408')

package() {
  install -Dm755 "./apexo" "${pkgdir}/usr/bin/apexo"
  install -Dm755 "./apexo-workflow-script" "${pkgdir}/usr/bin/apexo-workflow-script"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
