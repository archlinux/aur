# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=tuxrun
pkgver=1.13.0
pkgrel=1
pkgdesc="Command line tool for testing Linux under QEMU"
arch=('any')
url="https://tuxrun.org/"
license=('MIT')
depends=('python' 'python-argcomplete' 'python-jinja' 'python-requests' 'python-yaml' 'tuxlava>=0.29.0')
optdepends=('podman: run tests in containers (default runtime)'
            'docker: run tests in containers')
makedepends=('python-build' 'python-installer' 'python-flit-core')
checkdepends=('python-pytest' 'python-pytest-mock')
source=("https://files.pythonhosted.org/packages/source/t/tuxrun/tuxrun-$pkgver.tar.gz")
sha256sums=('68e38c6802a2362ad678907587f00b52d32f5a029ade45e4522043473b807b2c')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  if python -c 'import tuxlava' 2>/dev/null; then
    PYTHONPATH="$PWD" pytest
  fi
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
