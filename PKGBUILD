# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-utmosv2
pkgver=1.3.0
pkgrel=1
pkgdesc="Predict speech quality with the UTokyo-SaruLab mean opinion score model"
arch=(any)
url="https://github.com/sarulab-speech/UTMOSv2"
license=(MIT)
depends=(python 'python-numpy>=1.24.4' 'python-pytorch>=2.1.1' 'python-timm>=1.0.7'
         'python-librosa>=0.10.2' 'python-tqdm>=4.66.4' 'python-transformers>=4.42.4'
         python-typing_extensions python-torchvision python-torchaudio)
makedepends=(python-build python-installer python-setuptools python-wheel)
checkdepends=(python-pytest python-soundfile)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6ada8810dfcd89f9cc81f74ad34adb69d6b8c620aff2695252a5f4a6333e1d0a')

prepare() {
  cd "UTMOSv2-$pkgver"
  # Python 3.14 forkserver workers must pickle the model configuration.
  # Imported modules are not configuration values and cannot be pickled.
  sed -i -e 's/^from types import SimpleNamespace$/from types import SimpleNamespace, ModuleType/' \
         -e 's/if not k.startswith("__")}/if not k.startswith("__") and not isinstance(v, ModuleType)}/' \
         utmosv2/_core/create.py
}

build() {
  cd "UTMOSv2-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "UTMOSv2-$pkgver"
  python -m installer --destdir="$srcdir/check" dist/*.whl
  export PYTHONPATH="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -P -m pytest -q tests
}

package() {
  cd "UTMOSv2-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
