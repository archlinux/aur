pkgname=awf-qt5
pkgver=4.3.0
pkgrel=1
pkgdesc='Theme preview application for Qt 5'
url='https://github.com/luigifab/awf-extended'
license=('GPL3' 'MIT')
arch=('x86_64')
depends=('qt5-base' 'hicolor-icon-theme')
optdepends=('qt5-style-globalqss: for theme support' 'qt5-svg: for svg images')
makedepends=('desktop-file-utils' 'librsvg' 'ttf-dejavu')
#makedepends=('autoconf' 'automake' 'desktop-file-utils' 'gcc' 'gettext' 'qt5-base')
source=("https://github.com/luigifab/awf-extended/archive/v${pkgver}/awf-extended-${pkgver}.tar.gz")
sha256sums=('45388011fd9f968a20fe49e5ab21c8c5240ce66c1f2b77bff96e8a0e956c57e9')

prepare() {
  mv "awf-extended-$pkgver" "$pkgname-$pkgver"
}

build() {
  cd "$pkgname-$pkgver"
  autoreconf -fi
  ./configure --prefix=/usr --enable-only-qt5
  make -s
}

package() {
  cd "$pkgname-$pkgver"
  make install DESTDIR="$pkgdir"
  install -Dpm 644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  #install -Dpm 644 LICENSE  "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}