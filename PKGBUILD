pkgname=python-threejs_materials
_build_fragment="tag=v1.2.5"
pkgver=1.2.5
pkgrel=1
pkgdesc="A db to maintain materialx definitions"
arch=(any)
url="https://github.com/bernhard-42/threejs-materials"
license=(Apache-2.0)
depends=(
materialx
python-requests
openexr
python-pillow
python-pygltflib
python-numpy
)
checkdepends=(
python-pytest
)
makedepends=(
git
make
python-build
python-installer
python-wheel
)

source=("git+https://github.com/bernhard-42/threejs-materials#${_build_fragment}")
b2sums=('47535b5afdf28af6dabbab0b9d82d92bed2d2dc3aa42cde6ba8b94df586efa4372989068a747a926c0ba1eca7a05363d2a8d423916777143fd21dba246d83f5c')

pkgver() {
  cd threejs-materials
  git describe --tags | rev | cut -d- -f2- | rev | sed 's/-/.r/' | sed 's/^v//'
}

prepare() {
  cd threejs-materials
}

build() {
  cd threejs-materials
  make dist
  python -m build --wheel --no-isolation
}

check() {
  python -m venv --without-pip --system-site-packages --clear venv
  source venv/bin/activate
  
  cd threejs-materials
  python -m installer dist/*.whl

  # disable some tests that fail because of missing display
  LD_PRELOAD=/usr/lib/libjemalloc.so python -m pytest -v -s tests/

  deactivate
}

package() {
  cd threejs-materials
  python -m installer --destdir="$pkgdir" dist/*.whl
}
