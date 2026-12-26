pkgname=dabt-git
pkgver=0.7.2.r34.g0f96179
pkgrel=1
pkgdesc='Checks and repairs the Arabic settings of a Linux desktop, and adds what is missing'
arch=('any')
url='https://github.com/bilarabiya/dabt'
license=('MIT')
depends=('fontconfig' 'python')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
provides=('dabt')
conflicts=('dabt')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  printf '%s.r%s.g%s' "$(sed -n 's/^VERSION = "\(.*\)"/\1/p' dabt/__init__.py)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$pkgname"
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
