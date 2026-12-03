# Maintainer:  AlphaJack <alphajack at tuta dot io>
# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>
# Contributor: Mahdi Sarikhani <mahdisarikhani@outlook.com>
# Contributor: BigfootACA <bigfoot@classfun.cn>

_pypiname="fastavro"
pkgname="python-${_pypiname}"
pkgver=1.14.0
pkgrel=1
pkgdesc="Fast read/write of AVRO files"
arch=(
  'aarch64'
  'x86_64'
)
url="https://github.com/${_pypiname}/${_pypiname}"
license=(
  'MIT'
)
depends=(
  'glibc'
  'python>=3.10'
  'python-cramjam'
  'python-lz4'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-wheel'

  'python-setuptools'
  'cython'
)
checkdepends=(
  'python-pytest'
  'python-pandas'
  'python-zlib-ng'
)
_pkgsrc="${url##*/}-${pkgver}"
source=(
  "${url}/archive/refs/tags/${pkgver}/${_pkgsrc}.tar.gz"
)
b2sums=('8f36d067e28c07e49c731dde5068f91c9f04ff3d733dc5dd4993a79c1b6d0facef89da4d458479fcb32a144631f872342ea27490d15e3c7328e430148294ced4')

build() {
  cd "${srcdir}/${_pkgsrc}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${srcdir}/${_pkgsrc}"
  pytest -k "not test_cython_python"
}

package() {
  local site_packages="$(python -c "import site; print(site.getsitepackages()[0])")"

  cd "${srcdir}/${_pkgsrc}"
  python -m installer --destdir="${pkgdir}" dist/*.whl

  install -vDm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

  install -vd "${pkgdir}/usr/share/licenses/${pkgname}"
  ln -vsf "${site_packages}/${_pkgsrc}.dist-info/licenses/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
