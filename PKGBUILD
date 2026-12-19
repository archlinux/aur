pkgname=uefictl-bin
pkgver=0.2.0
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
  "uefictl-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/uefictl"
  "uefictl-${pkgver}-LICENSE::https://raw.githubusercontent.com/madmoh/uefictl/v${pkgver}/LICENSE"
)
sha256sums=('e9b82499b95a9a4e816d45434a3e1c054ea0e612e62d5151d6251be5e538cd06'
            'b0d856406ae0cccdb779efae1b2ce46db8ee5b7e5e889b314d494c847a85a731')

package() {
  install -Dm755 "uefictl-${pkgver}-x86_64" "${pkgdir}/usr/bin/uefictl"
  install -Dm644 "uefictl-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
