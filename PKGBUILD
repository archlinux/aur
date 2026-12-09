# Maintainer: Weather (Anonymous Name)

pkgname=python-lazurite
_pkg=lazurite
pkgver=0.13.0
pkgrel=1
pkgdesc='Unofficial shader development tool for Minecraft: Bedrock Edition with RenderDragon graphics engine'
arch=('any')
url="https://github.com/veka0/lazurite"
license=('LGPL-3.0')
depends=('python-json-five' 'python-pcpp' 'python-pycryptodome' 'python-sympy' 'python-mpmath' 'python-myers')
makedepends=('python-poetry-core' 'python-build' 'python-installer')
_checkdepends=('python-pytest' 'python-flask' 'python-django')
source=("$_pkg-$pkgver.tar.gz::$url/releases/download/v$pkgver/$_pkg-$pkgver.tar.gz")
sha256sums=('c99d209aadb3305c787f1c79ec36d6f07f14b8cf3b4575aca383a9f185f28390')

build() {
	cd "$_pkg-$pkgver"
	python -m build --wheel --no-isolation
}

_check() {
	cd "$_pkg-$pkgver"
	PYTHONPATH=./src pytest -x --disable-warnings
}

package() {
	cd "$_pkg-$pkgver"
	PYTHONHASHSEED=0 python -m installer --destdir="$pkgdir/" dist/*.whl
}

