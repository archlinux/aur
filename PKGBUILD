# Maintainer: RogueOwl <rogueowl2751@proton.me>
pkgname=arms-tui
pkgver=1.9.0
pkgrel=1
pkgdesc="Arms Room Management System - terminal UI for tracking arms room equipment"
arch=('any')
url="https://github.com/RogueOwl/ARMS"
license=('MIT')
depends=('python' 'python-textual')
optdepends=('cups: print the MAL directly to a printer'
            'poppler: read and search publications'
            'figlet: make a login banner from text'
            'figlet-fonts: more fonts for the login banner (AUR)'
            'figlet-fonts-extra: even more fonts for the login banner (AUR)'
            'sudo: set up a dedicated ARMS system with arms-dedicated')
install=arms-tui.install
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('21efb4ddf94f9af78220b0f38172637d98bef7af7264b1236614c08542546648')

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
