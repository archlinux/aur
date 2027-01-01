# Maintainer: Andrew Koidan <deathangel908@gmail.com>
pkgname=http-remote-pc-control
pkgver=4.1.1
PACKAGER="Andrew Koidan <deathangel908@gmail.com>"
tag=v4.1.1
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
sha256sums=('5b26aff2f68fb3c76639b17b5acf7532ea8f8540bc2e2c5e0bd1cf1520f3d337'
            '5349b8ad3764a97c51b8d193b5fc3b39282f3ed7cb0d60d0d83c39f97015ef69'
            'cf200a5773c510b195ec3622b39d34dae0f1b946d13de3ddd1afc307216d4340'
            'fe380234712d34fa60ee8dcfad9d3d43aa9e10fe57df088403b31777c714f4b9')

package() {
  install -D -m755 "${srcdir}/http-remote-pc-control-${tag}" "${pkgdir}/usr/bin/http-remote-pc-control"
  install -D -m644 "${srcdir}/openapi.json-${tag}" "${pkgdir}/usr/share/http-remote-pc-control/openapi.json"
  install -D -m644 "${srcdir}/http-remote-pc-control.service" "${pkgdir}/usr/lib/systemd/user/http-remote-pc-control.service"
}
