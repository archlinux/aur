pkgname=hoshi-bin
pkgver=1.3.2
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
  'efec57f23ce161a66be8d8e713bfdb89e85d7cc0a34b14d3a975999554db5ee9'
)

package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}"
}
