# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nanopi-bin
pkgver=0.19.3
pkgrel=1
pkgdesc="Small statically linked terminal coding agent for low-resource Linux machines"
arch=('x86_64' 'aarch64')
url="https://github.com/ChrisZhangJin/nanopi"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug' '!strip')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ChrisZhangJin/nanopi/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/nanopi-v${pkgver}-linux-x86_64-musl-wasm")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/nanopi-v${pkgver}-linux-aarch64-musl-wasm")
sha256sums=('42d10bc678d75ffc9fdbd50b6c41df997a2af487e68831812c15161eb28763e2')
sha256sums_x86_64=('0e4433233a7b594d5e73c6942b2f69b101e6c8f54967d1155e31b7aa5b7b9403')
sha256sums_aarch64=('c0d18783aa583d1a6d00f8775748300d2d0749c9a4d0168d8a72f7f9c2caaab2')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/nanopi"
  install -Dm644 "${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
