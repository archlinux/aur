# Maintainer: Agil Mammadov <mammadovagil@proton.me>
# Contributor: Evangelos Foutras <foutrelis@archlinux.org>

_name=sphinxcontrib-spelling
pkgname=python-$_name
pkgver=9.2.0
pkgrel=1
pkgdesc="Spelling checker for Sphinx"
arch=('any')
url="https://sphinxcontrib-spelling.readthedocs.io/"
license=('BSD-2-Clause')
depends=('python-sphinx' 'python-pyenchant')
makedepends=('git' 'python-build' 'python-installer' 'python-wheel'
             'python-hatchling' 'python-hatch-vcs')
source=("git+https://github.com/sphinx-contrib/spelling.git#tag=$pkgver")
sha256sums=('d458d44977b77dfabe59d4ecea0500d7b6faa5f5c24d7b6791cc9189acce0d9b')

build() {
  cd spelling
  python -m build --wheel --no-isolation
}

package() {
  cd spelling
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
