# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=flate-bin
pkgver=0.8.3
pkgrel=1
pkgdesc="Inflate, validate and diff Flux resources"
arch=('x86_64' 'aarch64')
url="https://github.com/home-operations/flate"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/flate_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/flate_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b014584efef9ce2f6525f0c08ba5aaba6ee17310721b94ffe38d6c8bc44ef322')
sha256sums_aarch64=('da3ac2c90d18eda82d9c7277dac2e5e9ee5ebee07a5f6fad77dcd89e4d9ef8a9')

package() {
  install -Dm755 "flate" "${pkgdir}/usr/bin/flate"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
