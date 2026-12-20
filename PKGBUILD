pkgname=hoshi-bin
pkgver=1.3.3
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
  '54a9d36d8d897e1e315f034b93028ace701ec8457585f3d87345008c0f004b0f'
)

package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}"
}
