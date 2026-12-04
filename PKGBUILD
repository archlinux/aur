# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=outl-bin
pkgver=0.13.10
pkgrel=1
pkgdesc="Local-first outliner"
arch=('x86_64' 'aarch64')
url="https://github.com/outlmd/outl"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/outl-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/outl-linux-arm64.tar.gz")
sha256sums_x86_64=('d03b8e39ed959bb3b635e47adff43ee531435b9f8c262e7fb9450ceb1cb32465')
sha256sums_aarch64=('47cc8fdd0a02cf633a02c4a3d85af9afbd13e4936b04d51d14416bb2c019b0f4')

package() {
  install -Dm755 "outl" "${pkgdir}/usr/bin/outl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
