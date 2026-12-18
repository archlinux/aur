# Maintainer: gilcu3
# Contributor:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>

_name="flatlatex"
pkgname="python-${_name}"
pkgver=1.1.1
pkgrel=1
pkgdesc="A LaTeX math converter to unicode text"
arch=('any')
url="https://gitlab.com/jbleger/${_name}"
license=('BSD-2-Clause')
depends=('python' 'python-regex')
# setup.py generates flatlatex/_unicode_ages.py from
# /usr/share/unicode/DerivedAge.txt
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools'
             'python-setuptools-scm' 'unicode-character-database')
checkdepends=('python-pytest')
_pkgsrc="${_name}"
source=("git+${url}.git#tag=v${pkgver}")
sha256sums=('419dc1e53bb1703965e5624e079b2451c1b85336c0b1dcb13c0882b4a1dc46b0')

build() {
  cd "${srcdir}/${_pkgsrc}"
  python -m build --wheel --no-isolation
}

check() {
  local site_packages=$(python -c "import site; print(site.getsitepackages()[0])")

  cd "${srcdir}/${_pkgsrc}"
  rm -rf test-env
  python -m installer --destdir=test-env dist/*.whl
  PYTHONPATH="${PWD}/test-env${site_packages}" pytest
}

package() {
  cd "${srcdir}/${_pkgsrc}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
