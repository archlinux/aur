# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=pikpaktui-bin
pkgver=0.0.69
pkgrel=1
pkgdesc="TUI and CLI client for PikPak cloud storage"
arch=('x86_64' 'aarch64')
url="https://github.com/bengerthelorf/pikpaktui"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/bengerthelorf/pikpaktui/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/pikpaktui-x86_64-linux.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/pikpaktui-aarch64-linux.tar.gz")
sha256sums=('9e388e61362a57c3ae5bc5661089f23ed9ed898fcb3ccf351a4b7fbab64b12d3')
sha256sums_x86_64=('221964b8c51bf4c6dccfc9ebb21f3ff7ba912545ad58cf7d41627d28c8b9b2cc')
sha256sums_aarch64=('486503f6fc24fb35e5a6a5f9099becec502bd457cc59149b07e3b4042689befa')

package() {
  install -Dm755 "pikpaktui" "${pkgdir}/usr/bin/pikpaktui"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
