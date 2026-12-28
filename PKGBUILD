# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname="fastermp-server-bin"
_pkgname="fastermp-server"
# build from https://fastermp.app/downloads/update.json; each build's server binary stays under /downloads/builds/<build>/
pkgver=214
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
source=("${_pkgname}-${pkgver}::https://fastermp.app/downloads/builds/${pkgver}/sixm-server-linux-x86_64"
        "${_pkgname}@.service"
        "${_pkgname}@.socket"
        "${_pkgname}.sysusers")
sha256sums=('61cec2b79ad2b095dcaa51db6ae2f71470ee77b3f86d5ee658694fc67682575f'
            '04f30b709310b415f53f4415edece381c737e499d4941de90e3350b7cc12d44f'
            'e1771414987b4bd83b9199ae235717b1eca981b332488f6efdc39733deb826a9'
            '81c251fffa1cd029118f4c2c941100beb08477df48fcc2f73e3b1bec8259e19b')

package() {
  install -D -m "755" "${srcdir}/${_pkgname}-${pkgver}" "${pkgdir}/usr/bin/${_pkgname}"
  install -D -m "644" "${srcdir}/${_pkgname}@.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}@.service"
  install -D -m "644" "${srcdir}/${_pkgname}@.socket" "${pkgdir}/usr/lib/systemd/system/${_pkgname}@.socket"
  install -D -m "644" "${srcdir}/${_pkgname}.sysusers" "${pkgdir}/usr/lib/sysusers.d/${_pkgname}.conf"
}
