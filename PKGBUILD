pkgname=python-chibi-lxc
_pyname=chibi_lxc
pkgver=1.2.2
pkgrel=1
pkgdesc="definition of lxc containers using python class and manage lxc similar to vagrant"
arch=('any')
url="https://pypi.org/project/chibi-lxc/"
license=('WTFPL')
groups=()
depends=("python-chibi" "python-chibi-donkey" "python-chibi-command" "python-hosts")
makedepends=("python-setuptools")
source=("https://files.pythonhosted.org/packages/source/${_pyname::1}/${_pyname//-/_}/${_pyname//-/_}-$pkgver.tar.gz")
sha256sums=('246e998bbe8c7e489d6ceb62abf1b9f75c2e99946b9f74f1e8190ccc4d7a4098')

build() {
	cd "$_pyname-$pkgver"
	python setup.py build
}

package() {
	cd $_pyname-${pkgver}
	python setup.py install --root="$pkgdir" --optimize=1
}
