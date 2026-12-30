pkgname=uefictl-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Show the motherboard firmware (UEFI or legacy BIOS) settings as the setup menu shows them (binary release)"
arch=('x86_64')
url="https://github.com/madmoh/uefictl"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("uefictl=${pkgver}")
conflicts=('uefictl' 'uefictl-git')
options=('!debug' '!strip')
source=(
  "${url}/releases/download/v${pkgver}/uefictl"
  "https://raw.githubusercontent.com/madmoh/uefictl/v${pkgver}/LICENSE"
)
sha256sums=('b0ea24806e58a2ec6c332beb0721c5a41546bb2dd9644c50d0ab91bc60632bae'
            'b0d856406ae0cccdb779efae1b2ce46db8ee5b7e5e889b314d494c847a85a731')

package() {
  install -Dm755 "uefictl" "${pkgdir}/usr/bin/uefictl"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
