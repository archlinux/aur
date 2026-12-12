# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=solace-nisshi-bin
pkgver=0.9.0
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
sha256sums_x86_64=('45000d791b9a0566caab966801c8ba938f7c3cb8ac77414a17083f4e385c65af')
sha256sums_aarch64=('e9e6a656e24fd05c141f85916c5947fdcfd7dee63212fc66e0d2aa682d62cdfe')

package() {
  install -Dm755 "./bin/nisshi" "${pkgdir}/usr/bin/nisshi"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
