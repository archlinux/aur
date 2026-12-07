# Maintainer: rugbedbugg <yes.par781@gmail.com>
pkgname=ly-lock
pkgver=0.4.1
pkgrel=1
pkgdesc="Wayland lock screen that looks and behaves like the ly display manager"
arch=('any')
url="https://github.com/rugbedbugg/ly-lock"
license=('WTFPL')
depends=(
  'gtk4'
  'gtk4-layer-shell'
  'kbd'
  'python'
  'python-gobject'
  'python-numpy'
  'python-opengl'
  'python-pam'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
checkdepends=('python-pytest')
optdepends=(
  'ly: settings and language files for the lock screen'
  'brightnessctl: F5 and F6 brightness keys'
)
backup=('etc/pam.d/ly-lock')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('91ad62b1597ccb45fc451e317662c3980c287ee372033f1ada0196b81164c06b')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  python -m pytest
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 pam/ly-lock "$pkgdir/etc/pam.d/ly-lock"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
