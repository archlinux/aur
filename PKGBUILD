# Maintainer: Eric Busch <me@etbus.ch>
_name=quickjs_ng
pkgname=python-quickjs-ng
pkgver=0.18.0.2
pkgrel=1
pkgdesc="Thin Python wrapper of the quickjs-ng JavaScript engine."
arch=('x86_64' 'aarch64')
url="https://github.com/genotrance/quickjs-ng"
license=('MIT')
depends=('python' 'glibc')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
checkdepends=('python-pytest')
# The sdist vendors the quickjs-ng engine sources (upstream-quickjs/) and
# compiles them into the _quickjs extension, so it doesn't link against
# extra/quickjs-ng. Installs as the top-level `quickjs` module.
source=("https://files.pythonhosted.org/packages/a8/1d/70ad022abc62a1cdacac1c5b50947e48453d4a3af88724cc5d04a3851247/$_name-$pkgver.tar.gz")
sha256sums=('a1a890300a5c460d7735481bc38e8ab10e6f06b733a517f7fa9887f6d121df40')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-$pkgver"
  rm -rf test-env
  python -m installer --destdir=test-env dist/*.whl
  local site_packages=$(python -c "import site; print(site.getsitepackages()[0])")
  PYTHONPATH="$PWD/test-env/$site_packages" python -m pytest -q tests
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
