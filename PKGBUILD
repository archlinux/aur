# Maintainer: Will Handley <wh260@cam.ac.uk>
pkgname=python-pyannote.metrics
_pyname=pyannote_metrics
pkgver=4.3.0
pkgrel=1
pkgdesc='Evaluation metrics for speaker diarisation, segmentation and detection (pyannote.metrics)'
arch=('any')
url='https://github.com/pyannote/pyannote-metrics'
license=('MIT')
depends=(
    'python>=3.10'
    'python-numpy'
    'python-pandas'
    'python-pyannote.core'      # AUR (ours)
    'python-pyannote.database'  # AUR (ours)
    'python-scikit-learn'
    'python-scipy'
)
makedepends=('python-build' 'python-installer' 'python-hatchling' 'python-hatch-vcs')
source=("https://files.pythonhosted.org/packages/source/${_pyname:0:1}/$_pyname/$_pyname-$pkgver.tar.gz")
sha256sums=('f7ce663ef99740d89430d1e114357d8070255e278cd345c55d215fa884bc26a5')

build() {
    cd "$_pyname-$pkgver"
    # upstream pins hatchling==1.32.0 exactly; Arch ships a newer 1.32.x
    python -m build --wheel --no-isolation --skip-dependency-check
}

package() {
    cd "$_pyname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
