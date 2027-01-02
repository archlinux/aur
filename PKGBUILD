# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=geni-bin
pkgver=1.4.0
pkgrel=1
pkgdesc="Database migration tool for Postgres, MariaDB, MySQL, SQLite and LibSQL"
arch=('x86_64' 'aarch64')
url="https://github.com/emilpriver/geni"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/emilpriver/geni/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/geni-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/geni-linux-arm64")
sha256sums=('04f8bf2c9be9d5ad0a982b4212faff8bad14a55ae48faa7d2c98c15ef1a77a9b')
sha256sums_x86_64=('e5339aadaec2a7748921e1e3d93f41e6be713218b449c026a288518e38bd53f8')
sha256sums_aarch64=('5ac8aa462613a382ab11d0051aa38dfdb78ecf6d81a96348abcc18817ee573b1')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/geni"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
