# Maintainer: Agil Mammadov <mammadovagil@proton.me>
# Contributor: Evangelos Foutras <foutrelis@archlinux.org>

_name=sphinxcontrib-spelling
pkgname=python-$_name
pkgver=9.3.0
pkgrel=1
pkgdesc="Spelling checker for Sphinx"
arch=('any')
url="https://sphinxcontrib-spelling.readthedocs.io/"
license=('BSD-2-Clause')
depends=('python-sphinx' 'python-pyenchant')
makedepends=('git' 'python-build' 'python-installer' 'python-wheel'
             'python-hatchling' 'python-hatch-vcs')
source=("git+https://github.com/sphinx-contrib/spelling.git#tag=$pkgver")
sha256sums=('eb4014106be841cfaddcb5e48a06b2d959c23359d506288b3741900920b23d5a')

build() {
  cd spelling
  python -m build --wheel --no-isolation
}

package() {
  cd spelling
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
