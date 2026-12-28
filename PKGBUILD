# Maintainer: yuhldr <yuhldr@qq.com>

pkgname=('python-phonopy')
pkgver=4.16.0
pkgrel=1
pkgdesc="Phonopy is an open source package for phonon calculations at harmonic and quasi-harmonic levels"
arch=('any')
url="https://github.com/phonopy/phonopy"
license=('BSD-3-Clause')
depends=(
    "python-numpy"
    "python-scipy"
    "phonors>=0.10.0"
    "phonors<0.11"
    "python-yaml"
    "python-matplotlib"
    "spglib>=2.5"
    "python-h5py"
    "python-symfc>=1.9"
)
optdepends=(
    "python-seekpath"
)
makedepends=(
    git
    python-build
    python-installer
    "python-setuptools>=77"
    python-setuptools-scm
)

source=("git+https://github.com/phonopy/phonopy.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
  cd "$srcdir"/phonopy
  rm -rf dist
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir"/phonopy
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
