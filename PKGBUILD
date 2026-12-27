# Maintainer: Clem Lorteau <ltui@lorteau.fr>

pkgname=ltui
pkgver=1.0.0
pkgrel=1
pkgdesc="A terminal user interface client for Lemmy"
arch=('any')
url="https://github.com/clorteau/ltui"
license=('MIT')
depends=(
  'python'
  'python-httpx'
  'python-pillow'
  'python-platformdirs'
  'python-rich'
  'python-textual'
  'python-textual-image'
)
makedepends=(
  'python-build'
  'python-hatchling'
  'python-installer'
)
checkdepends=(
  'python-pytest'
  'python-pytest-asyncio'
)
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('23a7b59550a16fa33c2d60573a72a67853909e452326b7e74e79fdb96f9214ae')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  # Run against the freshly built wheel, in a throwaway environment.
  local _site="$PWD/test-env"
  python -m installer --destdir="$_site" dist/*.whl
  local _purelib
  _purelib=$(python -c "import sysconfig; print(sysconfig.get_path('purelib'))")
  PYTHONPATH="$_site$_purelib" LTUI_CONFIG="$PWD/test-env/config.json" \
    python -m pytest -p no:cacheprovider tests
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
