pkgbase=qt-style-globalqss
pkgname=('qt5-style-globalqss' 'qt6-style-globalqss')
pkgver=2.0.0
pkgrel=1
pkgdesc='GlobalQSS style engine for Qt'
url='https://github.com/luigifab/globalqss'
license=('GPL2')
arch=('x86_64')
makedepends=('cmake' 'qt5-base>=5.10.0' 'qt6-base')
source=("https://github.com/luigifab/globalqss/archive/v${pkgver}/globalqss-${pkgver}.tar.gz")
sha256sums=('bd592fd4c6a7f2430bd7d2b1beb914138dff48178d270a46da534d8ab5554e54')

prepare() {
  mv "globalqss-$pkgver" "$pkgbase-$pkgver"
}

build() {
  cd "$pkgbase-$pkgver"
  cmake -S src -B build-qt5 -DQT_MAJOR=5
  cmake -S src -B build-qt6 -DQT_MAJOR=6
  cmake --build build-qt5
  cmake --build build-qt6
}

package_qt5-style-globalqss() {
  pkgdesc+=" 5"
  depends+=('qt5-base>=5.10.0')
  optdepends=('qt5-svg: for svg images')
  cd "$pkgbase-$pkgver"
  DESTDIR="$pkgdir" cmake --install build-qt5
  install -Dpm 644 data/profile.sh "$pkgdir/etc/profile.d/qt5-style-globalqss.sh"
  install -Dpm 644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  #install -Dpm 644 LICENSE  "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_qt6-style-globalqss() {
  pkgdesc+=" 6"
  depends+=('qt6-base')
  optdepends=('qt6-svg: for svg images')
  cd "$pkgbase-$pkgver"
  DESTDIR="$pkgdir" cmake --install build-qt6
  install -Dpm 644 data/profile.sh "$pkgdir/etc/profile.d/qt6-style-globalqss.sh"
  install -Dpm 644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  #install -Dpm 644 LICENSE  "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}