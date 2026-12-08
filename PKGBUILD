# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=web-cache-vulnerability-scanner-bin
_pkgname=web-cache-vulnerability-scanner
pkgver=2.0.0
pkgrel=1
pkgdesc="Scanner for web cache poisoning vulnerabilities (wcvs)"
arch=('x86_64' 'aarch64')
url="https://github.com/hackmanit/web-cache-vulnerability-scanner"
license=('Apache-2.0')
depends=('glibc')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/hackmanit/web-cache-vulnerability-scanner/${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/web-cache-vulnerability-scanner_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/web-cache-vulnerability-scanner_${pkgver}_linux_arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('b24f9bf18fc10b3f805b9b719411ccecbe1f40a619c242b9eefc4365b5dc4a58')
sha256sums_aarch64=('bac8d7beb5a388ed67d4733eee8b6aada1ef855cbb02c55a682b84b8bbee486e')

package() {
  install -Dm755 wcvs "${pkgdir}/usr/bin/wcvs"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
