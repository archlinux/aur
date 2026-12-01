pkgname=python-bd_materials
_build_fragment="tag=v0.2.5"
pkgver=0.2.5
pkgrel=1
pkgdesc="An optionated set of materials for build123d"
arch=(x86_64)
url="https://github.com/bernhard-42/bd_materials"
license=(Apache-2.0)
depends=(
python-build123d
python-typing_extensions
)
checkdepends=(
python-pytest
python-build123d
)
makedepends=(
git
python-setuptools-scm
python-build
python-installer
python-wheel
)

source=("git+https://github.com/bernhard-42/bd_materials#${_build_fragment}")
b2sums=('c7935da2c75cbccede3ec5b6384eea811af0cbf1117d767956d60d428955b01d07d829c7c0d1169b1f327f5aa6eca7f657264ae6098574f8b8f7346197cd3122')

pkgver() {
  cd bd_materials
  git describe --tags | rev | cut -d- -f2- | rev | sed 's/-/.r/' | sed 's/^v//'
}

prepare() {
  cd bd_materials
}

build() {
  cd bd_materials
  python -m build --wheel --no-isolation
}

check() {
  python -m venv --without-pip --system-site-packages --clear venv
  source venv/bin/activate
  
  cd bd_materials
  python -m installer dist/*.whl

  python -m pytest -v -s tests

  deactivate
}

package() {
  cd bd_materials
  python -m installer --destdir="$pkgdir" dist/*.whl
}
