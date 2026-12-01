pkgname=python-build123d
_build_fragment="tag=v0.12.0"
pkgdesc="A python CAD programming library"
pkgver=0.12.0
pkgrel=1
arch=('any')
url="https://github.com/gumyr/build123d"
license=('Apache-2.0')
depends=(
python-ocp
python-ocp_gordon
python-lib3mf
python-typing_extensions
python-numpy
python-scikit-learn
python-scipy
python-svgpathtools
python-sympy
python-anytree
python-ezdxf
ipython
python-ocpsvg
python-trianglesolver
python-webcolors
)
makedepends=(
git
python-setuptools-scm
python-build
python-installer
python-wheel
)
checkdepends=(
gnu-free-fonts
python-pytest
python-bd_materials
)
source=("git+https://github.com/gumyr/build123d#${_build_fragment}")
b2sums=('88341de821aaafa7148ada956a7f5b5266a2a9a26b5abec3ddcedf2b3005861e600932959aaba8ba9dab257755ecad596d832fba448e6e690ad6b3a9a4e638f7')

pkgver() {
  cd build123d
  git describe --tags | rev | cut -d- -f2- | rev | sed 's/-/.r/' | sed 's/^v//'
}

prepare() {
  cd build123d
}

build() {
  cd build123d
  python -m build --wheel --no-isolation
}

package() {
  cd build123d
  python -m installer --destdir="$pkgdir" dist/*.whl
}

check() {
  python -m venv --without-pip --system-site-packages --clear venv
  source venv/bin/activate
  python -m installer build123d/dist/*.whl

  cd build123d/tests
  python -m pytest .

  deactivate
}
