pkgname=awf-hdy
pkgver=4.3.0
pkgrel=1
pkgdesc='Theme preview application for Handy'
url='https://github.com/luigifab/awf-extended'
license=('GPL3' 'MIT')
arch=('x86_64')
depends=('gtk3>=3.24.1' 'libhandy>=1.0.0' 'libnotify>=0.7.0' 'hicolor-icon-theme')
makedepends=('librsvg' 'ttf-dejavu')
#makedepends=('autoconf' 'automake' 'desktop-file-utils' 'gcc' 'gettext' 'gtk3' 'libhandy')
conflicts=('awf-git')
source=("https://github.com/luigifab/awf-extended/archive/v${pkgver}/awf-extended-${pkgver}.tar.gz")
sha256sums=('45388011fd9f968a20fe49e5ab21c8c5240ce66c1f2b77bff96e8a0e956c57e9')

prepare() {
  mv "awf-extended-$pkgver" "$pkgname-$pkgver"
}

build() {
  cd "$pkgname-$pkgver"
  autoreconf -fi
  ./configure --prefix=/usr --enable-only-hdy
  make -s
}

package() {
  cd "$pkgname-$pkgver"
  make install DESTDIR="$pkgdir"
  install -Dpm 644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  #install -Dpm 644 LICENSE  "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}