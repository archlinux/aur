# Maintainer: Gonçalo Pereira <goncalo_pereira@outlook.pt>
pkgname=python-lib-detect-testenv
_name=lib_detect_testenv
pkgver=3.0.7
pkgrel=1
pkgdesc="Detects test environment like pytest, doctest or pyrunner on pycharm"
url="https://github.com/bitranox/lib_detect_testenv"
depends=(
    'python>=3.10'
    'python-rich-click>=1.9.9'
)
makedepends=('python-build' 'python-installer' 'python-hatchling>=1.27.0')
checkdepends=('python-pytest')
license=('MIT')
arch=('any')
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
sha256sums=('317faf753dccd1ef237e923b9d01e5678fc4ea095ddce2a97db7a8b13a62579c')

prepare() {
    cd "$srcdir/$_name-$pkgver"
    # Allow the newer Hatchling provided by Arch Linux.
    sed -i 's/hatchling>=1.27.0,<1.28/hatchling>=1.27.0/' pyproject.toml
}

build() {
    cd "$srcdir/$_name-$pkgver"
    python -m build --wheel --no-isolation
}

check() {
    cd "$srcdir/$_name-$pkgver"
    python -m pytest
}

package() {
    cd "$srcdir/$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
