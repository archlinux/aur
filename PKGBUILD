# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=code-on-incus-bin
pkgver=0.20.0
pkgrel=1
pkgdesc="Run each AI coding agent in its own Incus container"
arch=('x86_64' 'aarch64')
url="https://github.com/mensfeld/code-on-incus"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mensfeld/code-on-incus/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/coi-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/coi-linux-arm64")
sha256sums=('b86b2744481db41ab552d987135c68c38ce3a7a62221b0b696d8dbff1a8147c1')
sha256sums_x86_64=('bdcea8cccfc98c2f33994dfbb9c4d32e84df183267c31c93f3da81e454d969d3')
sha256sums_aarch64=('8825870b987109079fed6f9686090b383b31e6b2591e649f7018f2a4af89132e')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/coi"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
