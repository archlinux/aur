# Maintainer:  AlphaJack <alphajack at tuta dot io>
# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>
# Contributor: Mahdi Sarikhani <mahdisarikhani@outlook.com>
# Contributor: BigfootACA <bigfoot@classfun.cn>

_pypiname="fastavro"
pkgname="python-${_pypiname}"
pkgver=1.15.0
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
b2sums=('b4a4e3fa13f6a90f343d3bbaa688000dc2624704fe99651081edabcb8d4ab26d98c6c1fa6093501cf61460bd6104cd6dc4e4d1ff46bf939ed30a5d05dccf6a08')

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
