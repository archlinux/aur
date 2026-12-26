# Maintainer: Yakov Till <yakov.till@gmail.com>

_pyname=quokka-project
pkgname=python-${_pyname}
pkgver=0.6.2
pkgrel=1
pkgdesc='Fast and accurate binary exporter (Quokka Python API)'
arch=('any')
url='https://github.com/quarkslab/quokka/'
license=('Apache-2.0')
depends=('python' 'python-capstone' 'python-click' 'python-idascript'
         'python-magic' 'python-networkx' 'python-protobuf')
makedepends=('python-build' 'python-installer' 'python-protobuf-distutils' 'python-setuptools')
source=("quokka_project-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/q/${_pyname}/quokka_project-${pkgver}.tar.gz")
sha256sums=('0ac34c5bc8dfba54f7ac1a040d2a6e7a502e609bfa16800580486d5c2ce1d970')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${_pyname}/json" | jq -r '.info.version'
}

build() {
  cd "quokka_project-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "quokka_project-${pkgver}"
  local tmp
  tmp=$(mktemp -d)
  python -m zipfile -e "dist/quokka_project-${pkgver}-py3-none-any.whl" "${tmp}"
  PYTHONPATH="${tmp}" python -c 'import quokka'
  rm -rf "${tmp}"
}

package() {
  cd "quokka_project-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
