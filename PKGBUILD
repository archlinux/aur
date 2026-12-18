# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=puls-bin
pkgver=0.10.1
pkgrel=1
pkgdesc="System monitoring and management tool"
arch=('x86_64' 'aarch64')
url="https://github.com/word-sys/puls"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/puls-${pkgver}-x86_64-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/puls-${pkgver}-aarch64-linux-musl.tar.gz")
sha256sums_x86_64=('f1d0d525480119f038d9353d1b14e307e1fa4991588b1adc7a6fbe50f5c60f0b')
sha256sums_aarch64=('58e200ab9ea97c81837a6a500236ba5c6bec1c249edb2bd91155b9b0dcf0374a')

package() {
  install -Dm755 "puls" "${pkgdir}/usr/bin/puls"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
