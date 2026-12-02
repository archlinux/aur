# Maintainer: Johan Brandhorst <johan.brandhorst at gmail dot com>
pkgname=tinygo-bin
pkgver=0.45.0
pkgrel=2
epoch=
pkgdesc='TinyGo - Go for small spaces'
arch=('x86_64')
url='https://tinygo.org'
license=('BSD-3-Clause AND Apache-2.0 WITH LLVM-exception')
depends=('go>=2:1.26.0')
optdepends=('avrdude: flashing AVR/Arduino boards'
            'openocd: flashing and debugging embedded targets'
            'arm-none-eabi-gdb: tinygo gdb support for ARM targets'
            'avr-gdb: tinygo gdb support for AVR targets'
            'gdb: tinygo gdb support'
            'lldb: tinygo lldb support'
            'dfu-util: flashing DFU-based boards'
            'probe-rs: flashing and debugging probe-rs targets'
            'wasmtime: running and testing WASI WebAssembly binaries'
)
provides=('tinygo')
conflicts=('tinygo')
source=("https://github.com/tinygo-org/tinygo/releases/download/v${pkgver}/tinygo${pkgver}.linux-amd64.tar.gz"
        "https://raw.githubusercontent.com/tinygo-org/tinygo/v${pkgver}/LICENSE"
)
sha256sums=('a8557e525b8b125b02ca52b6ece5ec3bd9bda8e6d9a04321a3b3a9c5c82bc8a8'
            '4cb7d99a97ebd57584ea8398898c4b0bbbcb39662330712b43153efdad308766')

package() {
  install -d "${pkgdir}/usr/lib" "${pkgdir}/usr/bin"
  cp -r tinygo "${pkgdir}/usr/lib/"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"

  ln -sf /usr/lib/tinygo/bin/tinygo "${pkgdir}/usr/bin/tinygo"
}
