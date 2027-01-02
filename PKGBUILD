# Maintainer: Andrew Koidan <deathangel908@gmail.com>
pkgname=hotkey-hub
pkgver=4.4.0
tag=v4.4.0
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
  "hotkey-hub.desktop"
  "hotkey-hub.svg"
  "config.lua"
  "hotkey-hub.install"
)
options=(!strip)
sha256sums=('734b0ec44eaac9561983569f6b316291d2254eaf5cb91c6a65f701b28ce7483f'
            '9c865abd8f5dfb7b03fd6f89655ecfb0a50a7822ee3f1f8365e6e55a42fbcbd5'
            '9337510ed0a32bac0763e5b53e4cf6da38ec3b898c8e07e74adfbc902cc266d9'
            '7068493adcee67dd782e72216bc7fd016e51c3d21d042a84c1708bf894c4dfd6'
            '8ac46132b972daac087127cafbee651d1d4e21c5fddf45ecfac04958181f4376'
            '9de4888458a5eb67adcbb4199016f5e178f1bbe031f36dac937a35b92d3c90e3'
            '68057a4295c275c4fa167446806c792948980422c2e0838fe6075bc4ea4c69c6'
            '79e3b477dae91133609a011ec395131dc381d3dc4a8a9bc0d63cde68d03b4031')

package() {
  install -D -m755 "${srcdir}/hotkey-hub-${tag}" "${pkgdir}/usr/bin/hotkey-hub"
  install -D -m644 "${srcdir}/hotkey-hub.service" "${pkgdir}/usr/lib/systemd/user/hotkey-hub.service"
  install -D -m644 "${srcdir}/hotkey-hub.desktop" "${pkgdir}/usr/share/applications/hotkey-hub.desktop"
  install -D -m644 "${srcdir}/hotkey-hub.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/hotkey-hub.svg"
  install -D -m644 "${srcdir}/config.lua" "${pkgdir}/usr/share/hotkey-hub/config-example.lua"
  install -D -m644 "${srcdir}/CONFIG.md-${tag}" "${pkgdir}/usr/share/hotkey-hub/CONFIG.md"
  install -D -m644 "${srcdir}/hotkey-hub.d.lua-${tag}" "${pkgdir}/usr/share/hotkey-hub/hotkey-hub.d.lua"
}
