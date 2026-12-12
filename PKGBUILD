# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=noble-bin
pkgver=1.16.1
pkgrel=1
pkgdesc="A HUD terminal workspace with tabs and splits, git projects, system sensors and AI coding quota"
arch=('x86_64' 'aarch64')
url="https://github.com/MertSoylu/noble"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/noble-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/noble-linux-aarch64.tar.gz")
sha256sums_x86_64=('9b713980d36722b0941ed69e8b3bb475e86259c5c757147a6fdd39677dd4d689')
sha256sums_aarch64=('7931b9bf878e8eef7c042e7d7ca26325a5d4e96ca87dab11300e9f31af4db4c0')

package() {
  install -Dm755 "noble" "${pkgdir}/usr/bin/noble"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
