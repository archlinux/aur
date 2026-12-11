# Maintainer: Adrian Petrescu <adrian@apetre.sc>

pkgname=yada
pkgver=0.9.11
pkgrel=1
pkgdesc='Yet another dotfile aggregator'
arch=(any)
url=https://github.com/apetresc/yada
license=(MIT)
depends=(
  python
  python-click
  python-yaml
)
makedepends=(
  git
  python-build
  python-installer
  python-poetry-core
)
checkdepends=(
  python-pyfakefs
  python-pytest
)
# v0.9.11 was never tagged upstream
_commit=49b8b6bff7f5135f2beb8de89c0a5bcae965c1ee
source=(
  git+https://github.com/apetresc/yada.git#commit=${_commit}
)
sha256sums=('3104b46811e0d3d07096aaf7b86638a16d889ad725d6ba565e7e4450097a7759')

build() {
  cd ${pkgname}

  python -m build --wheel --no-isolation
}

check() {
  cd ${pkgname}

  # test_repo assumes $HOME is two levels deep (/home/<user>); the fs is faked, so it needn't exist
  HOME=/home/$USER PYTHONPATH=src pytest
}

package() {
  cd ${pkgname}

  python -m installer --destdir="${pkgdir}" dist/*.whl
}
