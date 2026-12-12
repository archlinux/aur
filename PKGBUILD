# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bragibooks-bin
pkgver=2.5.0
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
sha256sums_x86_64=('fd0385dcbe4dab629ac02a698f94336572d079d54a3505f99bfb4d675cb619d7')
sha256sums_aarch64=('c0a81bdf4ad32536d69101e2f11dd3762db9c2ad9ce328e5b7d2b6c2b4f28536')

package() {
  install -Dm755 "bragibooks" "${pkgdir}/usr/bin/bragibooks"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
