# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=python-fastapi-offline
_name=fastapi_offline
pkgver=1.7.7
pkgrel=3
pkgdesc='FastAPI without reliance on CDNs for documentation assets'
arch=('any')
url='https://github.com/tomaszmichalak/fastapi-offline'
license=('MIT')
depends=('python' 'python-fastapi')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("${_name}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/f/fastapi_offline/fastapi_offline-${pkgver}.tar.gz")
sha512sums=('92f110fed15777224990fa7af7568447eacea528028f7c4d42b03726482ab75dac0e572be0abad8c7e3e47e3f6ab9da44b5c6414d41a6fe3bfb35bea64251317')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
