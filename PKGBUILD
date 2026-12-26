# Maintainer: Yakov Till <yakov.till@gmail.com>

_pyname=protobuf-distutils
pkgname=python-${_pyname}
pkgver=1.0
pkgrel=1
pkgdesc='Distutils extension generating Python protobuf code with protoc'
arch=('any')
url='https://github.com/protocolbuffers/protobuf'
license=('BSD-3-Clause')
# generate_py_protobufs.py imports distutils, which CPython no longer ships;
# setuptools provides the shim.
depends=('python' 'python-setuptools')
makedepends=('python-build' 'python-installer' 'python-setuptools')
# The sdist ships no license file; the text comes from the protobuf release the
# 1.0 distribution was published alongside (2020-09-15).
source=("protobuf_distutils-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/p/protobuf-distutils/protobuf_distutils-${pkgver}.tar.gz"
        "protobuf-LICENSE::https://raw.githubusercontent.com/protocolbuffers/protobuf/v3.13.0/LICENSE")
sha256sums=('261f85fe785437be76955306b3a59434851bc18ba3acb71eed86374d0c969ae2'
            '6e5e117324afd944dcf67f36cf329843bc1a92229a8cd9bb573d7a83130fea7d')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${_pyname}/json" | jq -r '.info.version'
}

build() {
  cd "protobuf_distutils-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "protobuf_distutils-${pkgver}"
  local tmp
  tmp=$(mktemp -d)
  python -m zipfile -e "dist/protobuf_distutils-${pkgver}-py3-none-any.whl" "${tmp}"
  PYTHONPATH="${tmp}" python -c 'import protobuf_distutils.generate_py_protobufs'
  rm -rf "${tmp}"
}

package() {
  cd "protobuf_distutils-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl

  install -Dm644 "${srcdir}/protobuf-LICENSE" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
