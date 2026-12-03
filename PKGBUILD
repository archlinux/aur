# Maintainer: Will Handley <wh260@cam.ac.uk>
pkgname=python-pyannote.database
_pyname=pyannote_database
pkgver=6.3.0
pkgrel=1
pkgdesc='Reproducible experimental protocols for audio databases (pyannote.database)'
arch=('any')
url='https://github.com/pyannote/pyannote-database'
license=('MIT')
depends=(
    'python>=3.10'
    'python-pandas'
    'python-pyannote.core'   # AUR (ours)
    'python-yaml'
)
makedepends=('python-build' 'python-installer' 'python-hatchling' 'python-hatch-vcs')
source=("https://files.pythonhosted.org/packages/source/${_pyname:0:1}/$_pyname/$_pyname-$pkgver.tar.gz")
sha256sums=('56ba5e9c3262753ccd49344afb3fb91ecd84c3facb9a5af747d18ee6c70827e6')

build() {
    cd "$_pyname-$pkgver"
    # upstream pins hatchling==1.32.0 exactly; Arch ships a newer 1.32.x
    python -m build --wheel --no-isolation --skip-dependency-check
}

package() {
    cd "$_pyname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
