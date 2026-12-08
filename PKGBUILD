# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=artifactory_exporter-bin
pkgver=1.16.1
pkgrel=1
pkgdesc="Prometheus exporter for JFrog Artifactory"
arch=('x86_64')
url="https://github.com/peimanja/artifactory_exporter"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/peimanja/artifactory_exporter/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/artifactory_exporter-v${pkgver}-linux-amd64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('bfbf44139429a25bcec58f922043be5562f4056b94e79c5569b0f166a250487e')

package() {
  install -Dm755 "artifactory_exporter" "${pkgdir}/usr/bin/artifactory_exporter"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
