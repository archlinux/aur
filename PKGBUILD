# Maintainer: lucas007 <lucaszhou007@163.com>
pkgname=python-llguidance
_name=llguidance
pkgver=1.11.0
pkgrel=1
pkgdesc='Bindings for the Low-level Guidance (llguidance) Rust library'
arch=('x86_64')
url='https://pypi.org/project/llguidance/'
license=('Apache-2.0')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-maturin' 'python-setuptools' 'python-wheel' 'rust')
source=("https://files.pythonhosted.org/packages/9d/d8/e14cd32985287fb5ff9670253d31c804816df8f7496959625c9277325f79/llguidance-1.11.0.tar.gz")
sha512sums=('db677318273b03373d01289aab6d643a38db693323229a3f39547a2be73093cc7db299ccac1fb18021e609e4d581e7cc8a5cd90f3373490c0c0efb58f0aca197')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
