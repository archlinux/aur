# Maintainer: crazy <0crazy.dev@gmail.com>
pkgname=gdiff
pkgver=2.0.0
pkgrel=1
pkgdesc="CLI tool to copy git staged diffs along with a set of rules to the clipboard"
arch=('any')
url="https://github.com/0Crazy-0/gdiff"
license=('MIT')
depends=('python' 'git')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=(
  'wl-clipboard: for Wayland clipboard support'
  'xclip: for X11 clipboard support'
  'xsel: for X11 clipboard support'
)
source=("gdiff::git+https://github.com/0Crazy-0/gdiff.git#tag=v$pkgver")
sha256sums=('SKIP')

build() {
  cd "$srcdir/gdiff"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/gdiff"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
