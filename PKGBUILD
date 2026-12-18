# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=picolimbo-bin
pkgver=1.16.1+mc26.4.1
pkgrel=1
pkgdesc="Lightweight Minecraft limbo server supporting many protocol versions"
arch=('x86_64' 'aarch64')
url="https://github.com/Quozul/PicoLimbo"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Quozul/PicoLimbo/v${pkgver//+/%2B}/LICENSE")
sha256sums=('431acec7b850b67f2cd0fb63f9548a10cdbae7dfb1d5bdd2702eca4f39408a44')
sha256sums_x86_64=('9705e768745faf80d919d037b5362245d0fc4ac5d567ec1ab947c3b019690367')
sha256sums_aarch64=('3e7f7a6412f8ddb8e394987bec25ba1dfa31d69b21c62f5c025a65aedd1df2f9')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pico_limbo_linux-x86_64-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pico_limbo_linux-aarch64-gnu.tar.gz")

package() {
  install -Dm755 "pico_limbo" "${pkgdir}/usr/bin/pico_limbo"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
