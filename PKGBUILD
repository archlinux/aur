# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=kci-dev
pkgver=0.1.13
pkgrel=1
pkgdesc="Stand-alone tool for Linux kernel developers and maintainers to interact with KernelCI"
arch=('any')
url="https://kci.dev"
license=('LGPL-2.1-or-later')
depends=('python' 'python-click' 'python-gitpython' 'python-requests' 'python-tabulate' 'python-yaml')
makedepends=('python-build' 'python-installer' 'python-poetry-core')
optdepends=('python-matplotlib: coverage graphs in maestro'
            'python-numpy: coverage graphs in maestro'
            'python-mplcursors: interactive coverage graphs in maestro'
            'python-mcp: kci-dev mcp server')
source=("https://files.pythonhosted.org/packages/source/k/kci-dev/kci_dev-$pkgver.tar.gz")
sha256sums=('1932063da82cf0387c664f3afb71149d855b4007012d8943aa2c251f2395210f')

build() {
  cd "kci_dev-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "kci_dev-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
