# Maintainer: Andrew Koidan <deathangel908@gmail.com>
pkgname=hotkey-hub
pkgver=4.2.0
tag=v4.2.0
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
sha256sums=('a038af2df7117318e0d5d11e190e3e8cfcc58ec273f4c0b160fae890fcc3daf1'
            '211112f0e9de9fd92ea6eb77209ca17e1271512dac02b58e488585e1fb0888bc'
            '9df91e6f81c31e767400118623f7431e649c65d0bae08fb18893cd34719018eb'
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
