# Maintainer: lucas007 <lucaszhou007@163.com>
pkgname=python-llguidance
_name=llguidance
pkgver=1.10.1
pkgrel=1
pkgdesc='Bindings for the Low-level Guidance (llguidance) Rust library'
arch=('x86_64')
url='https://pypi.org/project/llguidance/'
license=('Apache-2.0')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-maturin' 'python-setuptools' 'python-wheel' 'rust')
source=("https://files.pythonhosted.org/packages/cc/43/a69d1894d4e3d30573ebc9ab4375228b8f36bae12b4f93db61980530028c/llguidance-1.10.1.tar.gz")
sha512sums=('e43ca8a75f6d4eca169bc68caea131fc6abf0c781a090d44ef875088fdf6b6da39de740d8162b1f51cc16bfa72ce97fd95b603fd14ed58d6ad59cc0b5a34a6d4')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
