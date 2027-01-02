pkgname=python-chibi-lxc
_pyname=chibi_lxc
pkgver=1.2.1
pkgrel=1
pkgdesc="definition of lxc containers using python class and manage lxc similar to vagrant"
arch=('any')
url="https://pypi.org/project/chibi-lxc/"
license=('WTFPL')
groups=()
depends=("python-chibi" "python-chibi-donkey" "python-chibi-command" "python-hosts")
makedepends=("python-setuptools")
source=("https://files.pythonhosted.org/packages/source/${_pyname::1}/${_pyname//-/_}/${_pyname//-/_}-$pkgver.tar.gz")
sha256sums=('d6a6364284d1cc61ee87329e9da61c79627485c66cba8135514333af00f5865b')

build() {
	cd "$_pyname-$pkgver"
	python setup.py build
}

package() {
	cd $_pyname-${pkgver}
	python setup.py install --root="$pkgdir" --optimize=1
}
