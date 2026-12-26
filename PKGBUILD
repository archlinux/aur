# Maintainer: Mateusz Maćkowski <mateusz@mackowski.org>
# Contributor: Dringsim <dringsim@qq.com>
# Contributor: Luis Martinez <luis dot martinez at disroot dot org>

pkgname=python-djlint
_pkg="${pkgname#python-}"
pkgver=1.54.17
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
sha256sums=('17151f86f30120e5257dc66eda0a477d53711adaeb056d2f4faeaece80a22b2c')

build() {
	cd "$_pkg-$pkgver" || exit
	python -m build --wheel --no-isolation
}

package() {
	cd "$_pkg-$pkgver" || exit
	python -m installer --destdir="$pkgdir" dist/*.whl
}
