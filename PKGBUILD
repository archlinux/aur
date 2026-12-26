# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname="fastermp-server-bin"
_pkgname="fastermp-server"
# server build from `sixm-server --version` (update.json gives the client build); upstream serves the tarball under an unversioned name
pkgver=198
pkgrel=1
pkgdesc="Dedicated FasterMP multiplayer server for Grand Theft Auto VI"
arch=("x86_64")
url="https://fastermp.app"
license=("GPL-3.0-or-later")
depends=("libgcc" "libstdc++" "glibc")
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=("!strip" "!debug")
install="${pkgname}.install"
source=("${_pkgname}-${pkgver}.tar.gz::https://fastermp.app/downloads/sixm-server-linux-x64.tar.gz"
        "${_pkgname}@.service"
        "${_pkgname}@.socket"
        "${_pkgname}.sysusers")
# the tarball's sum matches https://fastermp.app/downloads/SHA256SUMS.txt
sha256sums=('e486538f8d3d5d53874e3558c355c1d457dea1932dbf7f4a35df4b98456246f0'
            '04f30b709310b415f53f4415edece381c737e499d4941de90e3350b7cc12d44f'
            'e1771414987b4bd83b9199ae235717b1eca981b332488f6efdc39733deb826a9'
            '81c251fffa1cd029118f4c2c941100beb08477df48fcc2f73e3b1bec8259e19b')

package() {
  install -D -m "755" "${srcdir}/sixm-server/sixm-server" "${pkgdir}/usr/bin/${_pkgname}"
  install -D -m "644" "${srcdir}/${_pkgname}@.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}@.service"
  install -D -m "644" "${srcdir}/${_pkgname}@.socket" "${pkgdir}/usr/lib/systemd/system/${_pkgname}@.socket"
  install -D -m "644" "${srcdir}/${_pkgname}.sysusers" "${pkgdir}/usr/lib/sysusers.d/${_pkgname}.conf"
}
