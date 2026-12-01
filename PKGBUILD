# Maintainer: Smoolak <smoolak@gmail.com>
pkgname=python-assoc-scan
pkgver=0.1.0
pkgrel=1
pkgdesc='Associative scan in PyTorch with optional GPU acceleration'
arch=(any)
url='https://github.com/lucidrains/assoc-scan'
license=(MIT)
depends=('python-accelerated-scan>=0.3.0' 'python-einops>=0.8.0' 'python-pytorch>=2.0')
makedepends=(python-build python-setuptools python-wheel python-installer)
checkdepends=(python-pytest)
_commit=8570416ffd62de1d130a23b96c654a3e6d65706b
source=("$pkgname-$pkgver.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('5f36ad0335e02566572d4a4caaac97b46fe3902b1943e5db711463bdeb62efb0')

build() {
  cd "assoc-scan-$_commit"
  python -m build --wheel --no-isolation
}

check() {
  cd "assoc-scan-$_commit"
  python -m pytest tests
}

package() {
  cd "assoc-scan-$_commit"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
