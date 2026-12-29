pkgname=python-chibi-lxc
_pyname=chibi_lxc
pkgver=1.0.1
pkgrel=1
pkgdesc="definition of lxc containers using python class and manage lxc similar to vagrant"
arch=('any')
url="https://pypi.org/project/chibi-lxc/"
license=('WTFPL')
groups=()
depends=("python-chibi" "python-chibi-donkey" "python-chibi-command" "python-hosts")
makedepends=("python-setuptools")
source=("https://files.pythonhosted.org/packages/source/${_pyname::1}/${_pyname//-/_}/${_pyname//-/_}-$pkgver.tar.gz")
sha256sums=('390b8c51812c386529b44253f57e07992d32558a553d2ee79bf068265541bf66')

build() {
	cd "$_pyname-$pkgver"
	python setup.py build
}

package() {
	cd $_pyname-${pkgver}
	python setup.py install --root="$pkgdir" --optimize=1
}
