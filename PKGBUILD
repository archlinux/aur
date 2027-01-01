# Maintainer: Andrew Koidan <deathangel908@gmail.com>
pkgname=http-remote-pc-control
pkgver=4.1.0
PACKAGER="Andrew Koidan <deathangel908@gmail.com>"
tag=v4.1.0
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
sha256sums=('11600f3ef8d08e8d7d804263262c88e9de68ba6f86e2d319250c4231902d136f'
            'b966cd9de82ef294d18d18ee05ec7a9758884dfb1bd9ba392b2bba86ebd3774e'
            'cf200a5773c510b195ec3622b39d34dae0f1b946d13de3ddd1afc307216d4340'
            'fe380234712d34fa60ee8dcfad9d3d43aa9e10fe57df088403b31777c714f4b9')

package() {
  install -D -m755 "${srcdir}/http-remote-pc-control-${tag}" "${pkgdir}/usr/bin/http-remote-pc-control"
  install -D -m644 "${srcdir}/openapi.json-${tag}" "${pkgdir}/usr/share/http-remote-pc-control/openapi.json"
  install -D -m644 "${srcdir}/http-remote-pc-control.service" "${pkgdir}/usr/lib/systemd/user/http-remote-pc-control.service"
}
