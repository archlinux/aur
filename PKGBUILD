# Maintainer: Agil Mammadov <mammadovagil@proton.me>
# Contributor: Evangelos Foutras <foutrelis@archlinux.org>

_name=sphinxcontrib-spelling
pkgname=python-$_name
pkgver=9.3.2
pkgrel=1
pkgdesc="Spelling checker for Sphinx"
arch=('any')
url="https://sphinxcontrib-spelling.readthedocs.io/"
license=('BSD-2-Clause')
depends=('python-sphinx' 'python-pyenchant')
makedepends=('git' 'python-build' 'python-installer' 'python-wheel'
             'python-hatchling' 'python-hatch-vcs')
source=("git+https://github.com/sphinx-contrib/spelling.git#tag=$pkgver")
sha256sums=('006e18ac6cc4d472c62a5246823b9001a7023f4990a43c054760d21f7b78c140')

build() {
  cd spelling
  python -m build --wheel --no-isolation
}

package() {
  cd spelling
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
