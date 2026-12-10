# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pg_hardstorage-bin
pkgver=1.7.2
pkgrel=1
pkgdesc="PostgreSQL backup with continuous WAL streaming and base backups"
arch=('x86_64' 'aarch64')
url="https://github.com/cybertec-postgresql/pg_hardstorage"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pg_hardstorage_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pg_hardstorage_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('a4b4ccd29ea2dff29e4e3d0a5fdf6a8f6bb56d81923d220f8881d1b44321d761')
sha256sums_aarch64=('5baf84be8dbe42dc5ac31f82c335c07723fc0f88b8611181d2768cede49bd27f')

package() {
  install -Dm755 "pg_hardstorage" "${pkgdir}/usr/bin/pg_hardstorage"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
