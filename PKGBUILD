# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dynein-bin
_pkgname=dynein
pkgver=0.3.0
pkgrel=1
pkgdesc="Command-line interface for Amazon DynamoDB"
arch=('x86_64')
url="https://github.com/awslabs/dynein"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/awslabs/dynein/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dynein-linux.tar.gz")
sha256sums=('8c3400d0915084e20db7fb66f2ae59bc869b89f5b202547b4c8b255e2d3c41d3')
sha256sums_x86_64=('b90f297ed390a9d2e445049e0cae6a3e0e49ca5f93a6034722e22343986605b6')

package() {
  install -Dm755 dy -t "${pkgdir}/usr/bin"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
