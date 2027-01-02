# Maintainer: Andrew Koidan <deathangel908@gmail.com>
pkgname=http-remote-pc-control
pkgver=4.4.0
PACKAGER="Andrew Koidan <deathangel908@gmail.com>"
tag=v4.4.0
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
sha256sums=('c1be4cb80e55d2190591d89a3426c5433c5ffa5aca838a7214e009cc7990d43d'
            '5f8cab2353d6e43f8809f73e037718de5b548383e926a82d00bf4187076fa6e2'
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
