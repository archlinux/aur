# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wasi-vfs-bin
pkgver=0.6.4
pkgrel=1
pkgdesc="Virtual filesystem layer for WASI"
arch=('x86_64' 'aarch64')
url="https://github.com/kateinoigakukun/wasi-vfs"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/kateinoigakukun/wasi-vfs/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/wasi-vfs-cli-x86_64-unknown-linux-gnu.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/wasi-vfs-cli-aarch64-unknown-linux-gnu.zip")
sha256sums=('268872b9816f90fd8e85db5a28d33f8150ebb8dd016653fb39ef1f94f2686bc5')
sha256sums_x86_64=('bbbee57c25aae203fcb7fae74f4e1c41fabe3c9f03cee437df295c26c75aee51')
sha256sums_aarch64=('966284d485e7a609a5973b4aacc19c11c944782c58f4753d44f0fcfd7cc303af')

package() {
  install -Dm755 "wasi-vfs" "${pkgdir}/usr/bin/wasi-vfs"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
