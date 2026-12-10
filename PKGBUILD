# Maintainer: Praneeth Ashok Kumar <praneethashok14@gmail.com>
pkgname=retrotask
pkgver=1.0.0
pkgrel=1
pkgdesc="A classic-style task manager with tabs, green CPU/memory graphs and a status bar"
arch=('any')
url="https://github.com/praneethashok14/retrotask"
license=('MIT')
depends=('python' 'python-pyqt6' 'python-psutil' 'hicolor-icon-theme')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=('wmctrl: list and switch between open windows on X11'
            'polkit: start and stop system services from the Services tab')
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

build() {
  cd "$pkgname"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname"
  QT_QPA_PLATFORM=offscreen python -m unittest discover -s tests -v
}

package() {
  cd "$pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 data/retrotask.desktop "$pkgdir/usr/share/applications/retrotask.desktop"
  install -Dm644 data/retrotask.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/retrotask.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
