# Maintainer: madic-creates
_pkgname=gamescope-gui
pkgname=gamescope-gui-git
pkgver=r46.d8e21da
pkgrel=2
pkgdesc='GUI that builds gamescope launch options for Steam (git main)'
arch=('any')
url='https://github.com/madic-creates/gamescope-gui'
license=('MIT')
depends=('python' 'pyside6' 'python-yaml')
makedepends=('git' 'python-build' 'python-installer' 'python-hatchling' 'python-hatch-vcs')
optdepends=('gamescope: the compositor this tool configures')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git#branch=main")
# A git source has no fixed checksum.
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$_pkgname"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 src/gamescope_gui/data/gamescope-gui.desktop \
    "$pkgdir/usr/share/applications/gamescope-gui.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
