# Maintainer: tak0dan
pkgname=uni-pkg-git
pkgver=0.8.4.r67.g0b76f76
pkgrel=1
pkgdesc="UNI: one engine for native package managers and extra sources, with a command line, a catalogue, add-ons and widgets"
arch=('any')
url="https://github.com/tak0dan/UNI-pkg-manager"
license=('GPL-3.0-or-later')
depends=('python' 'python-rapidfuzz' 'python-rich' 'polkit' 'libarchive')
optdepends=('sunshine-store: the store on top of UNI, as a window and in the terminal'
            'suspcheck: checks every AUR recipe UNI builds for malware, sanctioned sources and maintainer alerts')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
provides=("uni-pkg=${pkgver%.r*}")       # the engine's own version, without the development suffix
conflicts=('uni-pkg')
source=("$pkgname::git+$url")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  local version
  version=$(sed -n 's/^__version__ = "\([^"]*\)".*/\1/p' uni/__init__.py)
  [ -n "$version" ] || { echo "no version in uni/__init__.py" >&2; return 1; }
  printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "$pkgname"
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm755 uni/engine/helper.py "$pkgdir/usr/lib/uni/sunstore-helper"
  install -Dm644 packaging/io.github.tak0dan.uni.packages.policy \
    "$pkgdir/usr/share/polkit-1/actions/io.github.tak0dan.uni.packages.policy"
  install -Dm644 packaging/uni-catalog.service "$pkgdir/usr/lib/systemd/user/uni-catalog.service"
  install -Dm644 packaging/uni-catalog.timer "$pkgdir/usr/lib/systemd/user/uni-catalog.timer"
  ln -sf uni "$pkgdir/usr/bin/sunstore"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  # a build folder with a default ACL would otherwise leave files only root can read
  chmod -R u=rwX,go=rX "$pkgdir"
}
