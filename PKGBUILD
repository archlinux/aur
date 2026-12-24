# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-pystoi
pkgver=0.4.1
pkgrel=1
pkgdesc="Short-time objective intelligibility scores for speech signals"
arch=('any')
url="https://github.com/mpariente/pystoi"
license=('MIT')
depends=('python' 'python-numpy' 'python-scipy')
makedepends=(python-build python-installer python-wheel python-setuptools)
checkdepends=(python-pytest python-oct2py)
source=("$pkgname-$pkgver.tar.gz::https://github.com/mpariente/pystoi/archive/refs/tags/v0.4.1.tar.gz")
sha256sums=('7434dd9e4b0409ad92e376db2cf60b4e713d9eeee2e2d0fae355aae13bdebfa9')

prepare() {
  cd pystoi-0.4.1
  sed -i -e 's/^import matlab.engine$/pytest.importorskip("matlab.engine")\nimport matlab.engine/' -e 's/scipy.hanning/np.hanning/g' tests/test_*.py
}

build() {
  cd pystoi-0.4.1
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" pystoi-0.4.1/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import numpy as np
from pystoi import stoi
rng = np.random.default_rng(7)
signal = rng.normal(size=32000)
noisy = signal + rng.normal(size=len(signal))
for extended in (False, True):
    clean = stoi(signal, signal, 16000, extended=extended)
    assert clean > 0.99 and clean > stoi(signal, noisy, 16000, extended=extended)
PY
  cd pystoi-0.4.1
  # The MATLAB reference requires a separately licensed engine.
  # Make the upstream reference functions visible to Oct2Py subprocesses.
  export OCTAVE_PATH="$PWD/tests/octave:${OCTAVE_PATH:-}"
  python -P -m pytest --import-mode=importlib tests
}

package() {
  cd pystoi-0.4.1
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
