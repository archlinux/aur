# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nrr-bin
pkgver=0.11.0
pkgrel=1
pkgdesc="Fast runner for npm package scripts"
arch=('x86_64' 'aarch64')
url="https://github.com/ryanccn/nrr"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ryanccn/nrr/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/nrr-x86_64-unknown-linux-musl.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/nrr-aarch64-unknown-linux-musl.zip")
sha256sums=('fb981668c18a279e285fc4d83fba1e836cc84dd4daa73c9697d3cfd2d8aca6e0')
sha256sums_x86_64=('c2437e34c4c7587ee13aeda7f6e12459542d840531f2fdbe195fc2ad03edcc0f')
sha256sums_aarch64=('7f0aa06f564398e6e75444e77f1f6906b84b1fb2579b53a3d7daf7f9b4a83683')

package() {
  install -Dm755 "nrr" "${pkgdir}/usr/bin/nrr"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
