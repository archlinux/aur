# Maintainer: Bardiya
pkgname=gowall-bin
pkgver=0.2.5
pkgrel=2
pkgdesc="A tool to convert a Wallpaper's color scheme - palette"
arch=('x86_64')
url="https://github.com/Achno/gowall"
license=('MIT')
depends=('glibc>=2.43')
provides=("gowall=${pkgver}")
conflicts=('gowall')
source=(
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/Achno/gowall/v${pkgver}/LICENSE"
)
source_x86_64=(
  "${pkgname}-${pkgver}-amd64-linux.tar.gz::${url}/releases/download/v${pkgver}/gowall-amd64-linux.tar.gz"
)
sha256sums=(
  '7e00e2a87d04dc6f86be3ecd403eb2ef997d31091c5024ce46abb761b7c42df8'
)
sha256sums_x86_64=(
  'a1f204548c1f70d2a032b30b540dc80af3745eb9b194941408ba139e8bd204d9'
)

package() {
  install -Dm755 "${srcdir}/gowall" "${pkgdir}/usr/bin/gowall"
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
