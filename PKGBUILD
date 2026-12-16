# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=laam
pkgver=0.15.0
pkgrel=1
pkgdesc="Remote control for Linaro Automation Appliances (LAA)"
arch=('any')
url="https://gitlab.com/Linaro/lava/appliance/laam"
license=('MIT')
depends=('python' 'python-aiohttp' 'python-mcp' 'python-pexpect' 'python-pydantic' 'python-yaml' 'python-requests'
         'python-requests-toolbelt' 'python-tqdm' 'python-websocket-client' 'python-yarl')
makedepends=('python-build' 'python-installer' 'python-flit-core')
checkdepends=('python-pytest' 'python-pytest-asyncio' 'python-pytest-httpserver')
source=("https://gitlab.com/Linaro/lava/appliance/laam/-/archive/v$pkgver/laam-v$pkgver.tar.gz")
sha256sums=('b0e4a96662deb57d231b3690bcc54cff7dcbbbdba3cd45d107cc541fbe7b78a5')

build() {
  cd "$pkgname-v$pkgver"
  python -m build --wheel --no-isolation --skip-dependency-check
}

check() {
  cd "$pkgname-v$pkgver"
  local site
  site="$(python -c 'import site; print(site.getsitepackages()[0])')"
  python -m installer --destdir=test_install dist/*.whl
  PATH="$PWD/test_install/usr/bin:$PATH" PYTHONPATH="$PWD/test_install$site" python -m pytest tests \
    --ignore=tests/console/test_laa.py \
    --ignore=tests/pythonmodule/test_laa.py \
    --ignore=tests/pythonmodule/test_mcp.py
}

package() {
  cd "$pkgname-v$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
