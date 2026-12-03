# Maintainer: Will Handley <wh260@cam.ac.uk>
pkgname=python-pyannote.core
_pyname=pyannote_core
pkgver=6.1.0
pkgrel=1
pkgdesc='Advanced data structures for handling temporal segments with attached labels (pyannote.core)'
arch=('any')
url='https://github.com/pyannote/pyannote-core'
license=('MIT')
depends=(
    'python>=3.10'
    'python-numpy'
    'python-pandas'
    'python-sortedcontainers'
)
makedepends=('python-build' 'python-installer' 'python-hatchling' 'python-hatch-vcs')
source=("https://files.pythonhosted.org/packages/source/${_pyname:0:1}/$_pyname/$_pyname-$pkgver.tar.gz")
sha256sums=('c2933aeb406d7d9ac2e182343ac995bec08e4bba83f8b7e46db2b38b03ecca22')

build() {
    cd "$_pyname-$pkgver"
    # upstream pins hatchling==1.32.0 exactly; Arch ships a newer 1.32.x
    python -m build --wheel --no-isolation --skip-dependency-check
}

package() {
    cd "$_pyname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
