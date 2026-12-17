# Maintainer: Freed-Wu <wuzhenyu@ustc.edu>

pkgname=tcl-ls
pkgver=1.0.1
pkgrel=1
pkgdesc='Tcl language server, checker, and metadata toolkit'
arch=('any')
url='https://github.com/lewis6991/tcl-ls'
license=('MIT')
depends=('python' 'python-pygls' 'tcl')
makedepends=('python-build' 'python-installer' 'python-hatchling')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2ffed0c2977d23af47f1678959b8d001764f32e09ca6a91ff8407fc754ea7d17')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" --prefix=/usr dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
