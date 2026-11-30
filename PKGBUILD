# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bragibooks-bin
pkgver=2.3.0
pkgrel=1
pkgdesc="Self-hosted audiobook library organizer with metadata matching and m4b merging"
arch=('x86_64' 'aarch64')
url="https://github.com/djdembeck/bragibooks"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/bragibooks_${pkgver}_linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/bragibooks_${pkgver}_linux-arm64.tar.gz")
sha256sums_x86_64=('48f2b374c6eab0b805b3f10c8b268156e6efaeed5acae6d125a2e59ac1c9e3f0')
sha256sums_aarch64=('3553436cf40b3101d4e67e93c9527aded3c1b382534c923c1744604ca4f2719e')

package() {
  install -Dm755 "bragibooks" "${pkgdir}/usr/bin/bragibooks"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
