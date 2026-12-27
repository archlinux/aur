# Maintainer: Aleks Ozolins <aleks@ozolins.xyz>
pkgname=orgwarrior-tui
pkgver=0.1.0
pkgrel=1
pkgdesc="Org mode's agenda in a terminal, full screen: a TUI over orgwarrior's engine"
arch=('any')
url="https://github.com/aleksozolins/orgwarrior-tui"
license=('GPL-3.0-or-later')
depends=('python' 'orgwarrior>=0.6.0' 'python-textual>=8.2.8' 'python-textual<9' 'python-rich')
makedepends=('python-build' 'python-installer' 'python-hatchling')
checkdepends=('python-pytest')
source=("https://files.pythonhosted.org/packages/source/o/orgwarrior-tui/orgwarrior_tui-$pkgver.tar.gz")
sha256sums=('bb2adb1510de27e76d37fceb74d7bd700ea3165428d0a3bfb8eccd579da992f1')

build() {
  cd "orgwarrior_tui-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "orgwarrior_tui-$pkgver"
  # The app's own tests need a running Emacs and orgwarrior's checkout.
  PYTHONPATH=src python -m pytest -q tests/test_rows.py tests/test_datesheet.py
}

package() {
  cd "orgwarrior_tui-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  # The wheel brings orgwarrior's command too (for pipx); here the
  # orgwarrior package has it.
  rm "$pkgdir/usr/bin/orgwarrior"
}
