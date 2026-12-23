# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-ema-pytorch
pkgver=0.8.5
pkgrel=1
pkgdesc="Exponential moving averages for PyTorch models and tensor trees"
arch=('any')
url="https://github.com/lucidrains/ema-pytorch"
license=('MIT')
_commit=ce891bb682a693f57a08cdd83315075100121c7e
depends=('python' 'python-numpy' 'python-pytorch>=2.0')
makedepends=('python-build' 'python-installer' 'python-hatchling')
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('fd8787bee2d44242835d00cf607bc71bcb01f5c0db63020eeace96a0a8eb5531')

build() {
    cd "ema-pytorch-$_commit"
    python -m build --wheel --no-isolation
}

check() {
    cd "ema-pytorch-$_commit"
    python -m pytest -v tests --junitxml="$srcdir/pytest-results.xml"
}

package() {
    cd "ema-pytorch-$_commit"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
