pkgname=hoshi-bin
pkgver=1.4.0
pkgrel=1
pkgdesc="Hoshi desktop app"
arch=('x86_64')
url="https://github.com/hoshi-io/hoshi"
license=('AGPL')

depends=(
  'gtk3'
  'webkit2gtk-4.1'
  'libmpv.so'
)

source=(
  "${url}/releases/download/v${pkgver}/hoshi-desktop-linux-v${pkgver}.deb"
)

sha256sums=(
  '0e436a9cbaa85c98962d4933d39898d8d90c954397f8f90cba4ebd5a14c5638d'
)

package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}"
}
