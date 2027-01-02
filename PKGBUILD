# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-dvc-studio-client
pkgver=0.24.0
pkgrel=1
pkgdesc="Python client for reporting DVC experiments and metrics to Iterative Studio"
arch=(any)
url="https://github.com/iterative/dvc-studio-client"
license=(Apache-2.0)
depends=(python python-dulwich python-requests python-voluptuous)
makedepends=(python-build python-installer python-setuptools python-setuptools-scm python-wheel)
checkdepends=(python-pytest python-pytest-mock python-pytest-cov)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('52b00681bdfcffdee8512096e6b639f28917698a70a8749b28f6b5bf12cd1dd7')

build() {
  cd "dvc-studio-client-$pkgver"
  SETUPTOOLS_SCM_PRETEND_VERSION="$pkgver" python -m build --wheel --no-isolation
}

check() {
  cd "dvc-studio-client-$pkgver"
  # The registry fixture expects a Git remote, absent from release archives.
  sed -i '/def _setenv(monkeypatch):/a\    monkeypatch.setenv("DVC_STUDIO_REPO_URL", "https://my/repo.git")' tests/test_model_registry.py
  PYTHONPATH=src python -m pytest -q tests
}

package() {
  cd "dvc-studio-client-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
