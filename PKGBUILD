# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nginx-ignition-bin
pkgver=2.53.1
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
sha256sums_x86_64=('ab9090eea98ab20d6d5865f116d619ee7f2187b7135fb71fc2afd8fc58a833f0')
sha256sums_aarch64=('7d56ed37894310eabf785642802e8d6938c55cb3ace934e4bd74ebd41b49b882')

package() {
  install -Dm755 "nginx-ignition" "${pkgdir}/usr/bin/nginx-ignition"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
