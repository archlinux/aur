# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pg_exporter-bin
pkgver=1.7.0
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
sha256sums_x86_64=('0d87c0a739e3ea820276568b678672ebf81c9ed34bec5044d1ba20ea5d0860ff')
sha256sums_aarch64=('57b62612cb75340b6a2ba2790ae50682b63635494129858724631588eff5975d')

package() {
  install -Dm755 "pg_exporter" "${pkgdir}/usr/bin/pg_exporter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
