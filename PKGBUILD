# Maintainer: Andrew Koidan <deathangel908@gmail.com>
pkgname=http-remote-pc-control
pkgver=4.0.0
PACKAGER="Andrew Koidan <deathangel908@gmail.com>"
tag=v4.0.0
pkgrel=1
pkgdesc="HTTP remote PC control tool"
arch=('x86_64')
url="https://github.com/akoidan/http-remote-pc-control"
license=('MIT')
depends=(
  gcc-libs
  glibc
)
install=http-remote-pc-control.install

source=(
  "http-remote-pc-control-${tag}::${url}/releases/download/${tag}/http-remote-pc-control.elf"
  "openapi.json-${tag}::${url}/releases/download/${tag}/openapi.json"
  "http-remote-pc-control.service"
  "http-remote-pc-control.install"
)
options=(!strip)
sha256sums=('3fd3090adb4e562b9bce53e64130b7202cc6ef2cd78291da938523a05b4825bd'
            'a60ec210d71c8a5c4a1b0f235f14334b81520f1601a2ecd793c9623638b6ad29'
            'd844a75cf4bfa21ca8197898b3bab2326f97afeb1385f3af41289c51e10fadc0'
            '4532a585abda240273e3244ae5adfafaa6c2492a346de166c13972f66db34f3b')

package() {
  install -D -m755 "${srcdir}/http-remote-pc-control-${tag}" "${pkgdir}/usr/bin/http-remote-pc-control"
  install -D -m644 "${srcdir}/openapi.json-${tag}" "${pkgdir}/usr/share/http-remote-pc-control/openapi.json"
  install -D -m644 "${srcdir}/http-remote-pc-control.service" "${pkgdir}/usr/lib/systemd/user/http-remote-pc-control.service"
}
