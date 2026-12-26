# Maintainer: Yakov Till <yakov.till@gmail.com>

_pyname=idascript
pkgname=python-${_pyname}
pkgver=0.4.2
pkgrel=1
pkgdesc='IDA Pro wrapper to launch scripts on binaries'
arch=('any')
url='https://github.com/quarkslab/idascript'
license=('Apache-2.0')
depends=('python' 'python-click' 'python-magic' 'python-progressbar' 'python-psutil')
makedepends=('python-build' 'python-installer' 'python-setuptools')
source=("${_pyname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${_pyname:0:1}/${_pyname}/${_pyname}-${pkgver}.tar.gz")
sha256sums=('3451dee5fd97e3be4a40bdf08c812ea2f33ae1be9f3259fddb7ce6695a9f1374')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${_pyname}/json" | jq -r '.info.version'
}

build() {
  cd "${_pyname}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${_pyname}-${pkgver}"
  local tmp
  tmp=$(mktemp -d)
  python -m zipfile -e "dist/${_pyname}-${pkgver}-py3-none-any.whl" "${tmp}"
  PYTHONPATH="${tmp}" python -c 'import idascript'
  rm -rf "${tmp}"
}

package() {
  cd "${_pyname}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
