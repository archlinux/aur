# Maintainer: madic-creates
pkgname=gamescope-gui
_name=gamescope_gui
pkgver=0.1.0
pkgrel=1
pkgdesc='GUI that builds gamescope launch options for Steam'
arch=('any')
url='https://github.com/madic-creates/gamescope-gui'
license=('MIT')
depends=('python' 'pyside6' 'python-yaml')
makedepends=('python-build' 'python-installer' 'python-hatchling' 'python-hatch-vcs')
optdepends=('gamescope: the compositor this tool configures')
# The sdist carries its version; GitHub's source archive has no git tags for hatch-vcs to read.
source=("$url/releases/download/v$pkgver/$_name-$pkgver.tar.gz")
sha256sums=('19851850afac8fbbf5ae108dc9a2c3ad183f22acaad6fedfc74318dcfd780c56')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 src/gamescope_gui/data/gamescope-gui.desktop \
    "$pkgdir/usr/share/applications/gamescope-gui.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
