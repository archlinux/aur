# Maintainer: David Jetelina <sour.soap5197@jtl.email>
pkgname=cheznav
pkgver=0.4.0
pkgrel=1
pkgdesc="TUI for chezmoi"
arch=('any')
url="https://github.com/djetelina/cheznav"
license=('MIT')
depends=(
  'python>=3.14'
  'python-textual'
  'chezmoi'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-uv-build'
  'python-wheel'
)
source=("cheznav-$pkgver.tar.gz::https://github.com/djetelina/cheznav/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('afb59f1fd4ccabbd74777c07fba3ffec7d6518875591abbe3e5aea59ba33e24f')

build() {
  cd "cheznav-$pkgver"
  # upstream pins uv_build<0.12.0 but newer versions build an identical wheel
  python -m build --wheel --no-isolation --skip-dependency-check
}

package() {
  cd "cheznav-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
