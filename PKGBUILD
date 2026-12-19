pkgname=uefictl-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Show UEFI settings as they appear in the firmware setup menu (upstream binary)"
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
sha256sums=('d7c32cd7cb1fe2d2db6d61632886c454f433d913159d11192c48118991e0c223'
            'b0d856406ae0cccdb779efae1b2ce46db8ee5b7e5e889b314d494c847a85a731')

package() {
  install -Dm755 "uefictl-${pkgver}-x86_64" "${pkgdir}/usr/bin/uefictl"
  install -Dm644 "uefictl-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
