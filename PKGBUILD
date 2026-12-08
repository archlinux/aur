# Maintainer: czyt <czytcn@gmail.com>
pkgname=blink1-tool-bin
pkgver=2.7.0
pkgrel=1
pkgdesc="Command-line tool for controlling blink(1) USB RGB LED"
arch=('x86_64' 'aarch64')
url="https://github.com/todbot/blink1-tool"
license=('custom')
depends=('libusb')
provides=('blink1-tool')
conflicts=('blink1-tool')
source_x86_64=("blink1-tool-x86_64-${pkgver}.zip::https://github.com/todbot/blink1-tool/releases/download/v${pkgver}/blink1-tool-v${pkgver}-linux-x86_64.zip")
source_aarch64=("blink1-tool-aarch64-${pkgver}.zip::https://github.com/todbot/blink1-tool/releases/download/v${pkgver}/blink1-tool-v${pkgver}-linux-aarch64.zip")
sha256sums_x86_64=('a62f44ab4ae51125ae66279311c6000f9f7081a361f3fce5d3601b36daf5594b')
sha256sums_aarch64=('3a9bc226a0f3f02fb085f9b13492641c34fd7be89d6b03a7c8783aaea8e5edb4')

package() {
    install -Dm755 blink1-tool "${pkgdir}/usr/bin/blink1-tool"
}
