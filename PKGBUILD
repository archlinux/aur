# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nginx-ignition-bin
pkgver=2.53.0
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
sha256sums_x86_64=('2dc41b01017d1d266711dd4ad2e422fb9b3fe24bfe3b4049b2a2a9016e491b57')
sha256sums_aarch64=('70d2e69ddf59ecb5193faf5df36760ec8f8d265e085744f608aeceb8b53aafbb')

package() {
  install -Dm755 "nginx-ignition" "${pkgdir}/usr/bin/nginx-ignition"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
