# Maintainer: Mateusz Maćkowski <mateusz@mackowski.org>
# Contributor: Dringsim <dringsim@qq.com>
# Contributor: Luis Martinez <luis dot martinez at disroot dot org>

pkgname=python-djlint
_pkg="${pkgname#python-}"
pkgver=1.54.18
pkgrel=1
pkgdesc='HTML Template Linter and Formatter'
arch=('any')
url='https://github.com/djlint/djLint'
license=('GPL-3.0-or-later')
depends=(
	'python'
	'python-click'
	'python-cssbeautifier'
	'python-jsbeautifier'
	'python-json5'
	'python-pathspec'
	'python-regex'
	'python-yaml')
makedepends=('python-build' 'python-installer' 'python-hatchling')
source=("https://files.pythonhosted.org/packages/source/${_pkg::1}/$_pkg/$_pkg-$pkgver.tar.gz")
sha256sums=('71c53c3c451b03a363f534fbe4b2df0349de835904d24ba41ecae4ad4b04b8c3')

build() {
	cd "$_pkg-$pkgver" || exit
	python -m build --wheel --no-isolation
}

package() {
	cd "$_pkg-$pkgver" || exit
	python -m installer --destdir="$pkgdir" dist/*.whl
}
