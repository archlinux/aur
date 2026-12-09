# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pg_exporter-bin
pkgver=1.7.2
pkgrel=1
pkgdesc="PostgreSQL and PgBouncer metrics exporter for Prometheus"
arch=('x86_64' 'aarch64')
url="https://github.com/pgsty/pg_exporter"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pg_exporter-${pkgver}.linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pg_exporter-${pkgver}.linux-arm64.tar.gz")
sha256sums_x86_64=('1629cd1d8e6a5e874cbbfa955f293bf177e0cef705db30f0997ac51c0226f05b')
sha256sums_aarch64=('793a3f77d91e10b412190d0ecc2c6fe8a292fe0186b2668bd8d2eb2312292e51')

package() {
  install -Dm755 "pg_exporter" "${pkgdir}/usr/bin/pg_exporter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
