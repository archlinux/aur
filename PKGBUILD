# Maintainer: Andrew Koidan <deathangel908@gmail.com>
pkgname=hotkey-hub
pkgver=4.5.0
tag=v4.5.0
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
sha256sums=('5b644e84feda7079c95a516fdee7a54ed5978f33f3e5750823e4b175869c6884'
            '0aa1aead6abbf893aaf85df12b6a5f7157ce8f5a3bcfb2404c8e8687dd3a53fc'
            '9d4dee67d47b91c57acf679ac25cee18cfb6d29834a957f69ed4be0169d4cb19'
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
