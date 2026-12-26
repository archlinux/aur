# Maintainer: Yakov Till <yakov.till@gmail.com>

_pyname=tritondse
pkgname=python-${_pyname}
pkgver=0.1.14
pkgrel=1
pkgdesc='Dynamic symbolic execution library built on Triton'
arch=('any')
url='https://github.com/quarkslab/tritondse'
license=('Apache-2.0')
depends=('python' 'python-cle' 'python-enum-tools' 'python-lief' 'python-networkx'
         'python-pyqbdi' 'python-quokka-project' 'python-triton-library')
makedepends=('python-build' 'python-installer' 'python-setuptools')
source=("${_pyname}-${pkgver}.tar.gz::https://github.com/quarkslab/tritondse/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('dd2ba0a583996b4584d54bb2fb7874a8c9f7eb8bc5011eac64f75feba211cb3a')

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
  PYTHONPATH="${tmp}${PYTHONPATH:+:${PYTHONPATH}}" \
    python -c 'import tritondse; assert tritondse.TRITON_VERSION'
  rm -rf "${tmp}"
}

package() {
  cd "${_pyname}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
