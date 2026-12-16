# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-ultralytics-platform
pkgver=0.2.10
pkgrel=1
pkgdesc='Typed Python SDK and command-line client for the Ultralytics Platform API'
arch=('any')
url='https://github.com/ultralytics/sdk'
license=('AGPL-3.0-only')
depends=('python>=3.11' 'python-httpx2>=2.18.1')
makedepends=('python-build' 'python-installer' 'python-uv-build>=0.12.3' 'python-uv-build<0.14')
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('58e39c32a7e126f003c1b8c205a2a3a2702ff164e1c7493dc0f46e4eb4e6baad')

prepare() {
  cd "sdk-$pkgver/sdk/python"
  sed -i 's/uv_build>=0.12.3,<0.13/uv_build>=0.12.3,<0.14/' pyproject.toml
  # util-linux already owns /usr/bin/ul.
  sed -i 's/^"ul" = /"ultralytics-platform" = /' pyproject.toml
}

build() {
  cd "sdk-$pkgver/sdk/python"
  python -m build --wheel --no-isolation
}

check() {
  cd "sdk-$pkgver"
  python -m installer --destdir="$srcdir/test-install" sdk/python/dist/*.whl
  local site_packages
  site_packages=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
  PYTHONPATH="$srcdir/test-install$site_packages" python -P -m pytest --import-mode=importlib tests/test_python_sdk.py
}

package() {
  cd "sdk-$pkgver/sdk/python"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
