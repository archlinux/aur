# Maintainer: Christopher Arndt <aur -at- chrisarndt -dot- de>

pkgname=faustdoctor
pkgver=0.2.1
pkgrel=1
pkgdesc="A post-processor for FAUST giving more flexibility at source generation"
arch=(any)
url="https://github.com/SpotlightKid/faustdoctor"
license=(LicenseRef-BSL-1.0-with-template-exception)
depends=(
  faust
  python
  python-jinja
)
makedepends=(
  python-build
  python-hatch
  python-installer
  python-wheel
)
source=("https://github.com/SpotlightKid/$pkgname/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha512sums=('c6479b33276c47f04adece64a2f325db87f046687665795f48d92c8e3e71f74951372635e42947666cacbaefb2b7b8fb75e20623bc56e8a5bb3a38eb5f5b1aaa')

build() {
  cd $pkgname-$pkgver
  python -m build --wheel --no-isolation
}

package() {
  cd $pkgname-$pkgver
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -vDm 644 LICENSE-EXCEPTION.md -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -vDm 644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
