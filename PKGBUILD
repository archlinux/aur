# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-fast-bss-eval
pkgver=0.1.4
pkgrel=1
pkgdesc="Blind audio source separation metrics for NumPy and PyTorch"
arch=('any')
url="https://github.com/fakufaku/fast_bss_eval"
license=('MIT')
depends=('python' 'python-numpy' 'python-scipy')
makedepends=(python-build python-installer python-wheel python-setuptools)
checkdepends=(python-pytest python-mir-eval python-pytorch)
optdepends=("python-pytorch: tensor and gradient support")
source=("$pkgname-$pkgver.tar.gz::https://github.com/fakufaku/fast_bss_eval/archive/refs/tags/v0.1.4.tar.gz")
sha256sums=('1e0cc954be21ffd044cbf63a7035035af7a07bf7b6496328a0ad1ea8ce7bba41')

prepare() {
  cd "fast_bss_eval-$pkgver"
  # NumPy 2 treats a batched right-hand side as a matrix. Explicitly
  # supply the singleton column for batched vectors only.
  python - <<'PY'
from pathlib import Path
p = Path("fast_bss_eval/numpy/metrics.py")
src = p.read_text()
assert src.count("np.linalg.solve(") == 4
src = src.replace("np.linalg.solve(", "_solve(")
src += """

def _solve(a, b):
    if b.ndim == a.ndim - 1:
        return np.linalg.solve(a, b[..., None])[..., 0]
    return np.linalg.solve(a, b)
"""
p.write_text(src)
PY
}

build() {
  cd fast_bss_eval-0.1.4
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" fast_bss_eval-0.1.4/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import numpy as np
import fast_bss_eval as bss
rng = np.random.default_rng(42)
reference = rng.standard_normal((2, 4096))
estimate = reference[::-1] + 0.01 * rng.standard_normal(reference.shape)
sdr, sir, sar, permutation = bss.bss_eval_sources(reference, estimate, filter_length=16)
assert list(permutation) == [1, 0]
assert min(sdr) > 30
PY
  cd fast_bss_eval-0.1.4
  python -P -m pytest --import-mode=importlib tests
}

package() {
  cd fast_bss_eval-0.1.4
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
