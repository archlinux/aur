# Maintainer: Ruben Gees <rubengees7@gmail.com>

pkgname=mqttx-clean-bin
pkgver=1.14.1
pkgrel=1
pkgdesc="A Powerful and All-in-One MQTT 5.0 client toolbox for Desktop, CLI and WebSocket."
arch=('x86_64')
url="https://mqttx.app"
license=('Apache')
depends=()
source=('https://www.emqx.com/en/downloads/MQTTX/v1.14.1/MQTTX_1.14.1_amd64.deb')
md5sums=('94ba94efb1b5ff6a9f0af8c16b6d2cb7')

package() {
    tar -xf data.tar.xz -C "${pkgdir}"
    mkdir --parents "${pkgdir}/usr/bin"
    ln -s /opt/MQTTX/mqttx "${pkgdir}/usr/bin/mqttx"
}
