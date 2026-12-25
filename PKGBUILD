pkgname=hoshi-bin
pkgver=1.3.4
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
  '386dfc29c41f205ada52f846cc7aac81e3724e7aa0d884665bbbfd7ab960c681'
)

package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}"
}
