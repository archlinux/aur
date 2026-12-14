# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=conflux-rust-bin
pkgver=3.2.0
pkgrel=1
pkgdesc="Rust implementation of the Conflux blockchain protocol"
arch=('x86_64' 'aarch64')
url="https://github.com/Conflux-Chain/conflux-rust"
license=('GPL-3.0-only')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Conflux-Chain/conflux-rust/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/conflux-v${pkgver}-linux-x86_64-glibc2.27.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/conflux-v${pkgver}-linux-aarch64-glibc2.27.tar.gz")
sha256sums=('928137f2380ba70c58a144bae385a66397c9fcf4a21db60825b908a99720ed0a')
sha256sums_x86_64=('c8dab7154bcd330018d3adc245848c484652ee5800aa33b3e9e96481c19d5e03')
sha256sums_aarch64=('6a59f796e6c77125d9d7d89f46514ab6f12e48ecc6e4b683921c82c195c37869')

package() {
  install -Dm755 "./conflux" "${pkgdir}/usr/bin/conflux"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
