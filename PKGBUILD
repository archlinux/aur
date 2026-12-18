# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=squeez-bin
pkgver=1.51.0
pkgrel=1
pkgdesc="Hook-based token compressor for AI coding CLIs"
arch=('x86_64' 'aarch64')
url="https://github.com/claudioemmanuel/squeez"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/claudioemmanuel/squeez/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/squeez-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/squeez-linux-aarch64")
sha256sums=('0ad859ba49ea50268b7cc3f2e9e670fd9b724a6df1b949c263d6f35a173ba087')
sha256sums_x86_64=('d67e36c9cd01803e845582dab8659eff1b6eb85254e858b631bddb8ee9d30b9a')
sha256sums_aarch64=('c117b4d8a87f912c4d712266bf048d9af1fe29b8801a9f9a6e166fbe98d0a29d')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/squeez"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
