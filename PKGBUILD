# Maintainer: Andrew Koidan <deathangel908@gmail.com>
pkgname=hotkey-hub
pkgver=4.1.0
tag=v4.1.0
pkgrel=1
pkgdesc="Allows to control remote PC (mouse/windows/keyboard/processses) using hotkeys on this pc"
arch=('x86_64')
url="https://github.com/akoidan/hotkey-hub"
license=('MIT')
depends=(
  gcc-libs
  glibc
)
optdepends=(
  'http-remote-pc-control: allows to control remote pc'
)

install=hotkey-hub.install
source=(
  "hotkey-hub-${tag}::${url}/releases/download/${tag}/hotkey-hub.elf"
  "CONFIG.md-${tag}::${url}/releases/download/${tag}/CONFIG.md"
  "hotkey-hub.d.lua-${tag}::${url}/releases/download/${tag}/hotkey-hub.d.lua"
  "hotkey-hub.service"
  "config.lua"
  "hotkey-hub.install"
)
options=(!strip)
sha256sums=('3c5f308b6cb9377408e1690c44562a30aca0bfcf0bfb850bab2806f62263784b'
            'f9005c90eca23068f5bf59d0cfd26c743478ba6c7ad2a4659f5b81be424f5959'
            '98cfe5b1ad5844927883ce2713030892c5bec21f69d0b0deb1dcca82b9b6254c'
            '7068493adcee67dd782e72216bc7fd016e51c3d21d042a84c1708bf894c4dfd6'
            '68057a4295c275c4fa167446806c792948980422c2e0838fe6075bc4ea4c69c6'
            '79e3b477dae91133609a011ec395131dc381d3dc4a8a9bc0d63cde68d03b4031')

package() {
  install -D -m755 "${srcdir}/hotkey-hub-${tag}" "${pkgdir}/usr/bin/hotkey-hub"
  install -D -m644 "${srcdir}/hotkey-hub.service" "${pkgdir}/usr/lib/systemd/user/hotkey-hub.service"
  install -D -m644 "${srcdir}/config.lua" "${pkgdir}/usr/share/hotkey-hub/config-example.lua"
  install -D -m644 "${srcdir}/CONFIG.md-${tag}" "${pkgdir}/usr/share/hotkey-hub/CONFIG.md"
  install -D -m644 "${srcdir}/hotkey-hub.d.lua-${tag}" "${pkgdir}/usr/share/hotkey-hub/hotkey-hub.d.lua"
}
