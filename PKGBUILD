# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tsk-bin
pkgver=0.15.0
pkgrel=1
pkgdesc="Terminal task board for you and your agents"
arch=('x86_64' 'aarch64')
url="https://github.com/smarzban/tsk"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tsk-v${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tsk-v${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('730aea861345b6c499759b4049e7edf7e4bfc022298d8794b7e6b9a02f31583e')
sha256sums_aarch64=('565a9e36ca33a6bc65fcc3337ea41d0fd8f6f84f24160e0b0283d6e41b57cf6c')

package() {
  install -Dm755 "tsk" "${pkgdir}/usr/bin/tsk"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
