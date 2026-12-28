# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=deceptifeed-bin
pkgver=0.80.0
pkgrel=1
pkgdesc="Honeypot servers with an integrated threat feed"
arch=('x86_64' 'aarch64')
url="https://github.com/r-smith/deceptifeed"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/r-smith/deceptifeed/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/deceptifeed_${pkgver}_linux_x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/deceptifeed_${pkgver}_linux_ARM64.tar.gz")
sha256sums=('56b0a39da2f45f9db6713737ed461a3b36225240ee51bac2bd9cb1d0fc510364')
sha256sums_x86_64=('e5b6a6b52e1ed7f2d008ef38125987c02f98ebdc8d6749a40913c95210c65564')
sha256sums_aarch64=('cf32073ea5b624a7979d30f5c53a4322ca2d948cc08a88bf198ad93f3d28ff2d')

package() {
  install -Dm755 "deceptifeed/deceptifeed" "${pkgdir}/usr/bin/deceptifeed"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
