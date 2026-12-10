# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=singleserver-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Run all your projects on a single server"
arch=('x86_64' 'aarch64')
url="https://github.com/dvassallo/singleserver"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/dvassallo/singleserver/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/singleserver-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/singleserver-linux-arm64")
sha256sums=('bf1b8265ffede879f90ce55440c13dac0810a3b155385decc868218e111b0f84')
sha256sums_x86_64=('bf16022e7cf3a089ee13a0d67d78baeba779c4f51471e0d2613d8ff02428c9ee')
sha256sums_aarch64=('9f996292232c3f014539c3bbc2f40b4996100d0d58e8cbdb18c2969dd3e1e9c7')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/singleserver"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
