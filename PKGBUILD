# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ls-interactive-bin
pkgver=1.9.0
pkgrel=1
pkgdesc="Interactive ls that lets you browse directories with the keyboard"
arch=('x86_64' 'aarch64')
url="https://github.com/araxeus/ls-interactive"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/araxeus/ls-interactive/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/lsi_v${pkgver}_x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/lsi_v${pkgver}_aarch64-unknown-linux-musl.tar.gz")
sha256sums=('5acb578edd6b3a60f9dd4d223e93fc14815e4f7c3091669271e86cb6d52f5125')
sha256sums_x86_64=('032a78a9ca7cf9fd3d609e0dea41dc8757efe74f5c520a9f1891c026aad9cf5c')
sha256sums_aarch64=('cf1fb420bfa793c3aaba9cbeae6f27d5279aabcdebb2331a8fb946d1d53d75b9')

package() {
  install -Dm755 "ls-interactive" "${pkgdir}/usr/bin/ls-interactive"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
