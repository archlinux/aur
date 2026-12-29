# Maintainer: Bingusfan360 <bingusfan360@proton.me>
#
# Rolling git build of `moss-language` (installs `moss-lang`, never `/usr/bin/moss`).

pkgname=moss-language-git
pkgver=0.7.1.r0.gc8c1557
pkgrel=1
pkgdesc="The MOSS language (git): native-first compiler, runtime, symbolic law verifier, and stdlib."
arch=('x86_64')
url="https://gitlab.com/Bingusfan360/mahoraga-language"
license=('AGPL-3.0-or-later')
depends=('python>=3.12' 'gcc')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
provides=('moss-language')
conflicts=('moss-language')
options=('!debug')
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "mahoraga-language"
  git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' || printf "0.7.1.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "mahoraga-language"
  python -m build --wheel --no-isolation
  MOSS_USE_PYTHON=1 bash bootstrap/build.sh >/dev/null
}

package() {
  cd "mahoraga-language"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm755 bootstrap/out/moss-bootstrap "$pkgdir/usr/lib/moss-language/moss-bootstrap"
  install -d "$pkgdir/usr/share/moss-language/std"
  cp -a std/*.moss "$pkgdir/usr/share/moss-language/std/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
