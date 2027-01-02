# Maintainer: Andrew Koidan <deathangel908@gmail.com>
pkgname=hotkey-hub
pkgver=4.6.0
tag=v4.6.0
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
sha256sums=('b2d0127eec88d5233b170d6fa027b52d9b814005f5fd4afefb0f206ccc9f91d3'
            '53906b45bd4c703866698c2a37009aebe42dcde43f49237b923362ae3aa976ef'
            '4b64745d0428213fcc6ae87bc42c5aaba5bdf51ef8ecb8aa27e2d24275950bd2'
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
