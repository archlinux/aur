pkgname=polkit-waycrate
pkgver=0.1.2
pkgrel=1.0
pkgdesc='polkit agent waycrate'
arch=('x86_64' 'aarch64')
url='https://github.com/waycrate/polkit-waycrate'
license=('MIT')
makedepends=('git' 'ninja' 'meson' 'rust')
depends=('polkit')
source=("${pkgname}-v${pkgver}.tar.gz::https://github.com/waycrate/polkit-waycrate/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('6366cc28f2d6968e10ec553543df7ceb3f8b2a90b90b8982403205478c29c41d')
options+=(!lto)

build() {
  cd ${pkgname}-$pkgver
  meson setup \
    -Dprefix=/usr \
    -Dlibexecdir=lib \
    -Dbuildtype=release \
    build
  meson compile -C build
}

package() {
  cd ${pkgname}-$pkgver
  DESTDIR="$pkgdir" ninja -C build install
}
