# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-mir-eval
pkgver=0.8.2
pkgrel=1
pkgdesc='Metrics for music information retrieval and audio processing'
arch=(any)
url=https://github.com/craffel/mir_eval
license=(MIT)
depends=(python python-numpy python-scipy python-decorator python-matplotlib)
makedepends=(python-build python-installer python-wheel python-setuptools)
checkdepends=(python-pytest python-pytest-cov python-pytest-mpl python-packaging)
source=('python-mir-eval-0.8.2.tar.gz::https://github.com/craffel/mir_eval/archive/refs/tags/0.8.2.tar.gz'
        'mir-eval-mpl311-29f521a1f9d5843a172e1ace6785b9796eb674b2.tar.gz::https://github.com/mir-evaluation/mir_eval/archive/29f521a1f9d5843a172e1ace6785b9796eb674b2.tar.gz')
sha256sums=(dc8575e4c05ff5c9a7117770b53d04acc2d426ec5d7b800d6bc17aaee6bb7c16
            7eea50a2acf6850386b018cf8f6366aeb52728197363324934bb53206093936e)

prepare() {
  mv mir_eval-0.8.2 source
  # Backport only upstream's Matplotlib 3.11 reference images (PR 440).
  cp mir_eval-29f521a1f9d5843a172e1ace6785b9796eb674b2/tests/baseline_images/test_display/*.png source/tests/baseline_images/test_display/
}

build() {
  cd source
  python -m build --wheel --no-isolation
}

check() {
  cd source
  export MPLBACKEND=Agg OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
  cd tests
  PYTHONPATH=.. python -m pytest -q
}

package() {
  cd source
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
