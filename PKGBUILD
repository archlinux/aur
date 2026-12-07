# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=clickhouse-bulk-bin
pkgver=1.4.3
pkgrel=1
pkgdesc="Collect many small ClickHouse inserts and send them in big batches"
arch=('x86_64' 'aarch64')
url="https://github.com/nikepan/clickhouse-bulk"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/clickhouse-bulk_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/clickhouse-bulk_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('61deacd8a53dba8d8af8bb38cd709c1567362c020317f0b078f74861aa0646b6')
sha256sums_aarch64=('a220b836c60a6c868535d69f0a4a649d8b6ead996e14a2748f87003379d0a822')

package() {
  install -Dm755 "clickhouse-bulk" "${pkgdir}/usr/bin/clickhouse-bulk"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
