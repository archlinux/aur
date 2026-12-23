# Maintainer: Marc Jose <marc at hahn-jose dot de>
# Contributor: Moritz Lipp <mlq@pwmt.org>

pkgname=gitinspector-git
_pkgname=${pkgname%-git}
pkgver=0.5.1.r23.gaedfb48
pkgrel=1
pkgdesc="Statistical analysis tool for git repositories (development version)"
arch=('any')
url="https://github.com/ejwa/gitinspector"
license=('GPL-3.0-or-later')
depends=('git' 'python')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_pkgname"
  git clean -dfx
  # Clones third-party repositories over the network
  rm -f tests/test_repositories.py
}

build() {
  cd "$_pkgname"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_pkgname"
  LANGUAGE=C PYTHONIOENCODING=utf-8 python -m unittest discover -v
}

package() {
  cd "$_pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 docs/gitinspector.1 -t "$pkgdir/usr/share/man/man1/"
}
