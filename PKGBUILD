# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=solace-nisshi-bin
pkgver=0.9.2
pkgrel=1
pkgdesc="Apache Kafka compatible broker with S3, PostgreSQL, SQLite, Apache Iceberg and Delta Lake"
arch=('x86_64' 'aarch64')
url="https://github.com/nisshi-io/solace-nisshi"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/nisshi-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/nisshi-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('b7369352ab61cf5e05322afdedee93bef1eebd84ef015b43ac1abeb2546c8ae3')
sha256sums_aarch64=('dc3743208c2f8963c4c8ae145ccd5a83969576f975f8f6bbccaf3422adf0e57b')

package() {
  install -Dm755 "./bin/nisshi" "${pkgdir}/usr/bin/nisshi"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
