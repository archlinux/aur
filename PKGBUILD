# Maintainer: George Tsiamasiotis <george@tsiamasiotis.gr>

pkgname=python-pyghdl
pkgver=6.1.0
pkgrel=1
arch=('any')
pkgdesc='GHDL python bindings and utilities'
url='https://github.com/ghdl/ghdl'
license=('GPL-2.0-or-later')

depends=(
	"libghdl=$pkgver"
	'python'
	'python-colorama'

	#  pyTooling[terminal] >= 10.3.0, < 11.0
	'python-pytooling>=10.3'
	'python-pytooling<11'

	#  pyVHDLModel ~= 0.44.0
	'python-pyvhdlmodel>=0.44'
	'python-pyvhdlmodel<0.45'
)
makedepends=(
	'python-build'
	'python-installer'
	'python-setuptools'
)
checkdepends=(
	'python-pytest'
)

source=(
	"ghdl-$pkgver.tar.gz::https://github.com/ghdl/ghdl/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('23af8b19f0e6e6a88229abd3714f4444ba89b18de46610833870dc0a6dcddce9')

build() {
	cd "ghdl-$pkgver"

	python -m build --wheel --no-isolation
}

check() {
	cd "ghdl-$pkgver"

	python -m pytest testsuite/pyunit
}

package() {
	cd "ghdl-$pkgver"

	python -m installer --destdir="$pkgdir" dist/*.whl
}
