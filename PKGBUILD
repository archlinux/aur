# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-gammatone
pkgver=1.0.3
pkgrel=1
pkgdesc="Auditory filter banks and gammatone spectrograms"
arch=('any')
url="https://github.com/Lightning-Sandbox/gammatone"
license=('BSD-3-Clause')
depends=(python python-numpy python-scipy python-matplotlib)
makedepends=(python-build python-installer python-wheel python-setuptools)
checkdepends=(python-pytest)
source=("$pkgname-$pkgver.tar.gz::https://github.com/Lightning-Sandbox/gammatone/archive/refs/tags/1.0.3.tar.gz")
sha256sums=('f2df951ab880aa07b034b8fd0d1ef30970d5ce5cc7902a993ade428d084e4377')

prepare() {
  cd gammatone-1.0.3
  # MATLAB stores these scalar arguments as one-element arrays.
  sed -i '/^def test_fft_gtgram(/,/^    signal =/s/inputs\["\(fs\|twin\|thop\|channels\|fmin\)"\]/np.asarray(&).item()/g' tests/test_fft_gtgram.py
  # Read the bundled MATLAB reference fixtures without pkg_resources.
  sed -i -e 's/from mock import/from unittest.mock import/' \
    -e 's/from pkg_resources import resource_stream/from pathlib import Path/' \
    -e "s/resource_stream(__name__, REF_DATA_FILENAME)/(Path(__file__).parent \/ REF_DATA_FILENAME).open('rb')/" tests/test_*.py
}

build() {
  cd gammatone-1.0.3
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" gammatone-1.0.3/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import numpy as np
from gammatone.filters import centre_freqs, make_erb_filters, erb_filterbank
freqs = centre_freqs(16000, 12, 80)
signal = np.sin(2*np.pi*440*np.arange(16000)/16000)
bands = erb_filterbank(signal, make_erb_filters(16000, freqs))
assert bands.shape == (12, 16000)
peak = np.argmax(np.sum(bands**2, axis=1))
assert abs(freqs[peak]-440) < 160
PY
  cd gammatone-1.0.3
  python -P -m pytest --import-mode=importlib tests
}

package() {
  cd gammatone-1.0.3
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 COPYING -t "$pkgdir/usr/share/licenses/$pkgname"
}
