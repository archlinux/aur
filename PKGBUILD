# Maintainer: Verdictan <support@verdictan.com>
pkgname=python-verdictan-client
pkgver=0.1.0
pkgrel=1
pkgdesc='Python client for the Verdictan gateway and control-plane API'
arch=('any')
url='https://verdictan.com/docs/api/'
license=('MIT')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/v/verdictan-client/verdictan_client-$pkgver.tar.gz")
sha256sums=('20338359f8dee6dc55e89c9d493681a97e472cb3fc695f38cbe27cefc50642fe')

build() {
  cd "verdictan_client-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "verdictan_client-$pkgver"
  python -c 'from verdictan import Client; Client("https://example.com", "test")'
}

package() {
  cd "verdictan_client-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
