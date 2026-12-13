# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pg_exporter-bin
pkgver=1.8.0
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
sha256sums_x86_64=('d8b230892e5a49181296670672ce4117801cfb79f8394978e61d4538ab220804')
sha256sums_aarch64=('8a83157a3642a8e01dd2615c06a5a1da06f37dbe539ff5bc94ff1a0ab4ad126d')

package() {
  install -Dm755 "pg_exporter" "${pkgdir}/usr/bin/pg_exporter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
