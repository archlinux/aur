# Maintainer: Bardiya
pkgname=gowall-bin
pkgver=0.2.5
pkgrel=1
pkgdesc="A tool to convert a Wallpaper's color scheme - palette"
arch=('x86_64')
url="https://github.com/Achno/gowall"
license=('MIT')
depends=('glibc')
provides=('gowall')
conflicts=('gowall')
source_x86_64=(
  "gowall-amd64-linux.tar.gz::https://github.com/Achno/gowall/releases/download/v${pkgver}/gowall-amd64-linux.tar.gz"
)
sha256sums_x86_64=(
  'a1f204548c1f70d2a032b30b540dc80af3745eb9b194941408ba139e8bd204d9'
)

package() {
  install -Dm755 "${srcdir}/gowall" "${pkgdir}/usr/bin/gowall"
}
