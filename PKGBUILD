# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ordewell-bin
pkgver=0.18.1
pkgrel=1
pkgdesc="Turn one goal into a plan graph run by parallel coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/ordewell/ordewell"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ordewell/ordewell/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ordewell-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ordewell-linux-arm64.tar.gz")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('28c9d3e1450a6cbbae16f9f24f8777b4b3c6b0e8942aefe5dd6d9961cca89702')
sha256sums_aarch64=('b766ad91edcfaf88e9f19cc52595d28cbbce07df5746beb1cb555a850734633a')

package() {
  install -Dm755 "ordewell" "${pkgdir}/usr/bin/ordewell"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
