# Maintainer: Xitee <Xitee1@users.noreply.github.com>

pkgname=ia-gui-git
pkgver=0.1.1.r13.g775c59f
pkgrel=1
pkgdesc="Native desktop uploader for the Internet Archive (development version)"
arch=('any')
url="https://github.com/Xitee1/ia-gui"
license=('AGPL-3.0-or-later')
depends=('pyside6' 'python-internetarchive')
makedepends=('git' 'python-build' 'python-installer' 'python-hatchling')
provides=("ia-gui=$pkgver")
conflicts=('ia-gui')
options=('!debug')
source=("ia-gui::git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd ia-gui
  git describe --tags --long --match 'v[0-9]*' | sed -E 's/^v//;s/-([0-9]+)-g([0-9a-f]+)$/.r\1.g\2/;s/-/./g'
}

build() {
  cd ia-gui
  python -m build --wheel --no-isolation
}

package() {
  cd ia-gui
  python -m installer --destdir="$pkgdir" dist/*.whl

  sed 's|{exec_path}|ia-gui|' src/ia_gui/data/ia-gui.desktop > ia-gui.desktop
  install -Dm644 ia-gui.desktop "$pkgdir/usr/share/applications/ia-gui.desktop"
  install -Dm644 src/ia_gui/data/ia-gui.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/ia-gui.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
