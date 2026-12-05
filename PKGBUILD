# Maintainer: lucas007 <lucaszhou007@163.com>
pkgname=python-llguidance
_name=llguidance
pkgver=1.9.1
pkgrel=1
pkgdesc='Bindings for the Low-level Guidance (llguidance) Rust library'
arch=('x86_64')
url='https://pypi.org/project/llguidance/'
license=('Apache-2.0')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-maturin' 'python-setuptools' 'python-wheel' 'rust')
source=("https://files.pythonhosted.org/packages/1e/2e/3b0e13c1e01d5598708a6e7b77c55f3ae9c6c4e242a50a239f03ee800630/llguidance-1.9.1.tar.gz")
sha512sums=('536074aa7ebb49ed5467ef3f15faf5ceaa77bfa69ac78a6a3f4a4022813cfb87a850d6b891d0182274e00d2d3d8b983ef7605f085206d4f3bc9747d7783f92d1')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
