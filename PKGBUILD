# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-pytorch-tabnet
pkgdesc='Attentive neural networks for tabular data in PyTorch'
pkgver=4.1.0
pkgrel=1
url=https://github.com/dreamquark-ai/tabnet
arch=(any)
license=(MIT)
checkdepends=(python-pytest)
makedepends=(python-build python-installer python-wheel python-poetry-core)
depends=(python python-numpy python-pytorch python-scipy python-scikit-learn python-tqdm python-pandas)
source=('python-pytorch-tabnet-02f394f039024a16eec6ce548e2cb9961b65c18b.tar.gz::https://github.com/dreamquark-ai/tabnet/archive/02f394f039024a16eec6ce548e2cb9961b65c18b.tar.gz')
sha256sums=(02373e57bde26256a51fb3ee9d88685b41b29ce274fdf6a21b6b881d81b30301)

prepare() {
  mv tabnet-02f394f039024a16eec6ce548e2cb9961b65c18b source
  cd source
  # The former Poetry backend moved into poetry-core; preserve project metadata.
  sed -i 's/"poetry>=0.12"/"poetry-core>=1.0.0"/; s/poetry.masonry.api/poetry.core.masonry.api/' pyproject.toml
}

build() {
  cd source
  python -m build --wheel --no-isolation
}

check() {
  python -m venv --system-site-packages --without-pip "$srcdir/check-env"
  "$srcdir/check-env/bin/python" -m installer source/dist/*.whl
  "$srcdir/check-env/bin/python" -I -m pytest --import-mode=importlib -v \
    source/tests --junitxml="$srcdir/pytest-results.xml"
}

package() {
  cd source
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
