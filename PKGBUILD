# Maintainer: czyt <czytcn@gmail.com>
pkgname=blink1-tiny-server-bin
pkgver=2.7.0
pkgrel=1
pkgdesc="Simple HTTP JSON API server to control blink(1) USB RGB LED"
arch=('x86_64' 'aarch64')
url="https://github.com/todbot/blink1-tool"
license=('custom')
depends=('libusb')
provides=('blink1-tiny-server')
conflicts=('blink1-tiny-server')
source_x86_64=("blink1-tiny-server-x86_64-${pkgver}.zip::https://github.com/todbot/blink1-tool/releases/download/v${pkgver}/blink1-tiny-server-v${pkgver}-linux-x86_64.zip")
source_aarch64=("blink1-tiny-server-aarch64-${pkgver}.zip::https://github.com/todbot/blink1-tool/releases/download/v${pkgver}/blink1-tiny-server-v${pkgver}-linux-aarch64.zip")
sha256sums_x86_64=('b16e0ba2d87f4dcf71ab8b9cc7d0a7f757a606a9ea63a0bd8c1f9dc3ae3a89d1')
sha256sums_aarch64=('f67b3cd68265a0e0e1df7efc92859df0da67d6f42bcc38e33e88eb6e0f4a29ab')

package() {
    install -Dm755 blink1-tiny-server "${pkgdir}/usr/bin/blink1-tiny-server"
}
