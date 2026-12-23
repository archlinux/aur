# Maintainer: Marc Jose <marc at hahn-jose dot de>
# Contributor: Moritz Lipp <mlq@pwmt.org>

pkgname=gitinspector
pkgver=0.5.1
pkgrel=1
pkgdesc="Statistical analysis tool for git repositories"
arch=('any')
url="https://github.com/ejwa/gitinspector"
license=('GPL-3.0-or-later')
depends=('git' 'python')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('5c35d11894aa140e71a20d0175e25d740881c19c119db182aabe27a387316cff')

prepare() {
  cd "$pkgname-$pkgver"
  # Clones third-party repositories and needs the git history of gitinspector itself
  rm -f tests/test_repositories.py
}

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  LANGUAGE=C PYTHONIOENCODING=utf-8 python -m unittest discover -v
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 docs/gitinspector.1 -t "$pkgdir/usr/share/man/man1/"
}
