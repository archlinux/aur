# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Mark Wagie <mark.wagie@proton.me>

_name=python-libei
pkgname="${_name}"
pkgver=0.9.0
pkgrel=1
pkgdesc="Python bindings for libei, libeis and liboeffis — the Wayland input-emulation libraries."
arch=('any')
url="https://github.com/ctrondlp/$pkgname"
license=('MIT')
depends=(
  'libei'
  'python'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
checkdepends=('python-pytest')
optdepends=('python-gobject: RemoteDesktop portal over D-Bus')

source=("$_name-$pkgver.tar.gz::https://github.com/ctrondlp/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4b59a7db2cff2c391a7391b0896df6def453f211cc720c0b8befb55b991f9938')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_name-$pkgver"
  python -m venv --clear --without-pip --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -I -m pytest
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

