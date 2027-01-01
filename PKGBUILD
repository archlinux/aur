# Maintainer: Andrew Koidan <deathangel908@gmail.com>
pkgname=hotkey-hub
pkgver=4.3.0
tag=v4.3.0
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
sha256sums=('9aeda8e3c103014726956049171bd3045ceee182a41a1bdaf70063726c57b181'
            '069b89bda7ef08f1f0def7def519f07cb7e9f80fd9e4e9b7294d0457f65d0337'
            'f9745a71410d67101b9f02bc8d3082f483775071533d6be4456d1e24476560b7'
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
