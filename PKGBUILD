# Maintainer: Marcel W. Wysocki <maci.stgn@gmail.com>
pkgname=tiiny
_pkgname=tiiny-sdk
pkgver=0.2.0
pkgrel=1
pkgdesc='Minimal agent CLI with provider abstraction, tool calling and system prompt assembly'
arch=('any')
url="https://pypi.org/project/${_pkgname}/"
license=('MIT')
depends=('python' 'python-openai' 'python-prompt_toolkit' 'python-requests')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("${_pkgname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/t/${_pkgname}/tiiny_sdk-${pkgver}.tar.gz")
sha256sums=('b728caf3eb69a7d3360e51d7f82f19f45a4ca235bffb70de7c5ff48e74523579')

build() {
  cd "tiiny_sdk-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "tiiny_sdk-${pkgver}"
  PYTHONPATH=src python -m tiiny_cli --help >/dev/null
}

package() {
  cd "tiiny_sdk-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 README.md "$pkgdir/usr/share/doc/${pkgname}/README.md"
}
