# Maintainer: Andrew Koidan <deathangel908@gmail.com>
pkgname=http-remote-pc-control
pkgver=4.5.0
PACKAGER="Andrew Koidan <deathangel908@gmail.com>"
tag=v4.5.0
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
  "http-remote-pc-control.desktop"
  "http-remote-pc-control.svg"
  "http-remote-pc-control.install"
)
options=(!strip)
sha256sums=('0a8e35c2084c0143543409f5e4341a9cc6508422c72cb974f33dea8f74e719ca'
            'e9d248fe16c546d61653916eea293db7471ac846edde37710d22711c4a7bc56e'
            'cf200a5773c510b195ec3622b39d34dae0f1b946d13de3ddd1afc307216d4340'
            'd14a4c19d639c7e0db49bfdde41d0973a2b5d305acac130966f506b1067655fa'
            '8e17633784505f9a2d8e9fa93efec1adcd4ea7454c52019c305efd80b64d71dc'
            'fe380234712d34fa60ee8dcfad9d3d43aa9e10fe57df088403b31777c714f4b9')

package() {
  install -D -m755 "${srcdir}/http-remote-pc-control-${tag}" "${pkgdir}/usr/bin/http-remote-pc-control"
  install -D -m644 "${srcdir}/openapi.json-${tag}" "${pkgdir}/usr/share/http-remote-pc-control/openapi.json"
  install -D -m644 "${srcdir}/http-remote-pc-control.service" "${pkgdir}/usr/lib/systemd/user/http-remote-pc-control.service"
  install -D -m644 "${srcdir}/http-remote-pc-control.desktop" "${pkgdir}/usr/share/applications/http-remote-pc-control.desktop"
  install -D -m644 "${srcdir}/http-remote-pc-control.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/http-remote-pc-control.svg"
}
