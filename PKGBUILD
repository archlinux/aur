# Maintainer: Luc Khai Hai <lkh42t@gmail.com>

pkgname=python-sphinx-lint
_name=${pkgname#python-}
pkgver=1.1.0
pkgrel=1
pkgdesc='Check for stylistic and formal issues in .rst and .py files included in the documentation.'
arch=('any')
url=https://github.com/sphinx-contrib/sphinx-lint
license=('PSF-2.0')
depends=('python' 'python-polib' 'python-regex')
makedepends=('git' 'python-build' 'python-hatch-vcs' 'python-hatchling' 'python-installer')
source=("$pkgname::git+$url#tag=v$pkgver")
b2sums=('7394e06b2c1195868e72b9102d075b4a02fed0d704c792306d6bbdb5c56eb753f31e6250ce36a1b671df501da4e7948d87f138c610db0e450411a10bbb99ea54')

build() {
  cd "$pkgname"
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname"
  python -m installer --destdir="${pkgdir}" dist/*.whl
}

# vi: sts=2 sw=2 et
