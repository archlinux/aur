# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pydns-scanner-bin
_pkgname=pydns-scanner
pkgver=2.0.5
pkgrel=1
pkgdesc="DNS resolver scanner with a terminal UI"
arch=('x86_64' 'aarch64')
url="https://github.com/xullexer/pydns-scanner"
license=('MIT')
depends=('glibc' 'zlib')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/xullexer/pydns-scanner/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/pydns-scanner-linux")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/pydns-scanner-linux-aarch64")
sha256sums=('c11d92c5a0493fad3205dc7f6bf17b826d79887db6e0ab2ce8750faad7f072a2')
sha256sums_x86_64=('2199fe41c8d0219d7fecca4f5ecaa006bc31bd44d284d6b9b697bac3301cde77')
sha256sums_aarch64=('48bbb08557dfc6083f805c8d9a0e7d611b7cd3733372488458cd0a5d35c8a3a4')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
