# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dependency-validator-bin
pkgver=1.2.1
pkgrel=1
pkgdesc="Check whether the versions of specified libraries are up to date"
arch=('x86_64' 'aarch64')
url="https://github.com/Cadeusept/dependency-validator"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dependency-validator-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dependency-validator-linux-arm64.tar.gz")
sha256sums_x86_64=('77cc7c170e6c9ad405440cda41b42cb24dfe5a14f475ff26d2345e7d896d6b7c')
sha256sums_aarch64=('baef8369128a5a5434307a7bc02d9eefc18e84353c3582468a72ab65f5241633')

package() {
  install -Dm755 "dependency-validator" "${pkgdir}/usr/bin/dependency-validator"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
