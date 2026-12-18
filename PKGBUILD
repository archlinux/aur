# Maintainer: RogueOwl <rogueowl2751@proton.me>
pkgname=arms-tui
pkgver=1.2.0
pkgrel=1
pkgdesc="Arms Room Management System - terminal UI for tracking arms room equipment"
arch=('any')
url="https://github.com/RogueOwl/ARMS"
license=('MIT')
depends=('python' 'python-textual')
optdepends=('cups: print the MAL directly to a printer'
            'sudo: set up a dedicated ARMS system with arms-dedicated')
install=arms-tui.install
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('386530e8b0c39ae6978a07f4aa2cf7894e8c041f60c2bac6baaf62d0e3f8e981')

build() {
  cd "ARMS-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "ARMS-$pkgver"
  PYTHONPATH="$PWD" python -m pytest tests/ -q
}

package() {
  cd "ARMS-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm755 packaging/arms-dedicated "$pkgdir/usr/bin/arms-dedicated"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
