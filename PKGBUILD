# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=kirk
pkgver=4.2.0
pkgrel=1
pkgdesc="Test executor for the Linux Test Project"
arch=('any')
url="https://github.com/linux-test-project/kirk"
license=('GPL-2.0-or-later')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=('ltp: the test suites to run'
            'python-asyncssh: run tests on a remote host over SSH'
            'python-msgpack: run tests through LTX')
source=("https://files.pythonhosted.org/packages/source/k/kirk/kirk-$pkgver.tar.gz")
sha256sums=('92007f840a2a0af387b6f0d88f51f5c710853238ff3bd9d2b91a34f731739c06')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  PYTHONPATH="$PWD" python -m libkirk.main --help >/dev/null
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
