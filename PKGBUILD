# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=port-buddy-bin
pkgver=1.0.20
pkgrel=1
pkgdesc="Expose local ports to the internet"
arch=('x86_64' 'aarch64')
url="https://github.com/amak-tech/port-buddy"
license=('Apache-2.0')
depends=('glibc' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/amak-tech/port-buddy/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/portbuddy-linux-x64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/portbuddy-linux-arm64")
sha256sums=('cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30')
sha256sums_x86_64=('41db5d42d0360fcad9a275ceb5b59b2215cbe51726b2b8b884930c1004d628af')
sha256sums_aarch64=('330dc9092a5c8a1dd0a9fb6b3d30c2feb27e09f36645396d119bf2baf937e171')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/portbuddy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
