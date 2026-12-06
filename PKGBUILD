# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=geni-bin
pkgver=1.3.4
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
sha256sums_x86_64=('da6ae719a68e817510a08628ec1a700ade992e0e1e63be684b6f80bb86f39f91')
sha256sums_aarch64=('79a0df2c00628c6448c88648b2e754e6a7a97664ea3cfa5d3b4fe6e68b0c2628')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/geni"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
