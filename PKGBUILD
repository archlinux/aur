# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=crossdesk-server-bin
pkgver=1.1.49
pkgrel=1
pkgdesc="Relay server for CrossDesk remote desktop"
arch=('x86_64' 'aarch64')
url="https://github.com/kunkundi/crossdesk-server"
license=('LGPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/kunkundi/crossdesk-server/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/crossdesk_server-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/crossdesk_server-linux-arm64")
sha256sums=('ea8af5e789cb2d4e9b10bce3874982ade163b749b6bfbdb32e2df21c4d106de1')
sha256sums_x86_64=('c8e2aaf59b5d58d84c01c8700d6dcf8acd0a2febf9454e11660b6edf49f1f187')
sha256sums_aarch64=('82e2db885943b825c9c756367b75f6e64f81cf96513e016789cf83696c60d7fa')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/crossdesk_server"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
