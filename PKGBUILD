# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Aseem Athale <athaleaseem@gmail.com>

_name=mathparse
pkgname=python-${_name}
pkgver=0.2.12
pkgrel=1
pkgdesc="A Python library for evaluating natural language mathematical equations."
arch=('any')
url="https://github.com/gunthercox/${_name}"
license=('MIT')
depends=('python')
makedepends=('python-setuptools' 'python-build' 'python-installer' 'python-wheel')

source=("$pkgname-$pkgver.tar.gz"::${url}/archive/refs/tags/${pkgver}.tar.gz)
sha512sums=('b62371a1875548a181ae9fe9949c80b393cf9e49ebde27519def785d3e65ffb4b4e5978c283557206903c8e5d37930ee74d3498037fb6176fa0a765b5980e799')

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm 644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

