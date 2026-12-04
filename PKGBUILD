# Maintainer: Fred Mitchell <fred.mitchell@gmx.de>

pkgname=hekate-git
_pkgname=hekate
pkgver=0.3.0.r1.g7017538
pkgrel=1
pkgdesc='Header-only C++23 command-line parser with nested sub-commands (git master)'
arch=('any')
url='https://github.com/flajann2/hekate'
license=('MIT')
makedepends=('cmake' 'git')
checkdepends=('gtest')
provides=("$_pkgname=${pkgver%%.r*}")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git#branch=master")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cmake -B build -S "$_pkgname" \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_LIBDIR=lib \
    -DHEKATE_ENABLE_EXAMPLES=OFF \
    -DHEKATE_ENABLE_TESTS=ON
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$_pkgname/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 "$_pkgname/README.org" -t "$pkgdir/usr/share/doc/$pkgname/"
}
