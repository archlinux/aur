# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=todotxt-tui-bin
pkgver=0.3.1
pkgrel=1
pkgdesc="Terminal interface for Todo.txt"
arch=('x86_64')
url="https://github.com/fanteria/todotxt-tui"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/fanteria/todotxt-tui/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/todotxt-tui-v${pkgver}-x86_64-unknown-linux-musl.tar.gz")
sha256sums=('163c57cf1ea50092a0fd0d065174220f09753383147a61e583af19118cd485f0')
sha256sums_x86_64=('5e5b8f7097004a7e0767bb9700b194a00e055afe9d50f3b1504200b82dff55c4')

package() {
  install -Dm755 "todotxt-tui-v${pkgver}-x86_64-unknown-linux-musl/todotxt-tui" "${pkgdir}/usr/bin/todotxt-tui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
