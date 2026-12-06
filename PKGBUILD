# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nginx-ignition-bin
pkgver=2.52.0
pkgrel=1
pkgdesc="An user interface for the nginx web server, aimed at developers and enthusiasts that don't want to manage configuration files manually"
arch=('x86_64' 'aarch64')
url="https://github.com/lucasdillmann/nginx-ignition"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/nginx-ignition-${pkgver}.linux-amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/nginx-ignition-${pkgver}.linux-arm64.zip")
sha256sums_x86_64=('94570d3a4ffd4f02c892c96ea5ac67f8a1a0e4f0cd3dbb5085b07be38685a9ae')
sha256sums_aarch64=('8accef735dc306093922b03e9141a7aa441711109e85fd297b227ab2437a3c47')

package() {
  install -Dm755 "nginx-ignition" "${pkgdir}/usr/bin/nginx-ignition"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
