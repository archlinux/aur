# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bitbang-cli-bin
pkgver=0.5.5
pkgrel=1
pkgdesc="Share your machine as a URL over peer-to-peer WebRTC"
arch=('x86_64' 'aarch64')
url="https://github.com/richlegrand/bitbang-cli"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/richlegrand/bitbang-cli/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/bitbang-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/bitbang-linux-arm64")
sha256sums=('e3d24cc5ce1e01fcd02d1d4dabd7f79db03355ec6783d922c9c65d6668fc255a')
sha256sums_x86_64=('b9c44c1f3742ac986ea4af40a2062a6b0bf89e6c80968789f86a6a76aa9a2890')
sha256sums_aarch64=('2dc5e132287f3de0fab48267447719ab24aaaa4fca8348909f88586b5c3af199')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/bitbang"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
