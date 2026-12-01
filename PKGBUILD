# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pg_glimpse-bin
pkgver=0.7.1
pkgrel=1
pkgdesc="Terminal-based PostgreSQL dashboard for monitoring queries, locks, replication, and performance"
arch=('x86_64' 'aarch64')
url="https://github.com/dlt/pg_glimpse"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pg_glimpse-v${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pg_glimpse-v${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('77f53ece0e038d6f7f1f60515588ed661b0474135ec58e654b8f699a8454d728')
sha256sums_aarch64=('aa0d48b5b16859785ca4ebdb21c68e2872d83d1505143851f8761c9e5a392866')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="pg_glimpse-v${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="pg_glimpse-v${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/pg_glimpse" "${pkgdir}/usr/bin/pg_glimpse"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
