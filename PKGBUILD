# Maintainer: Javier Castro <dev at javiercastro period xyz>
# Contributor: Alex Hirzel <alex at hirzel period us>

pkgname='python-wagtail'
_name=${pkgname#python-}
pkgver='8.1.1'
pkgrel=1
pkgdesc="A Django content management system."
url="https://wagtail.org/"
depends=(
	'python-anyascii'
	'python-asgiref'
	'python-beautifulsoup4'
	'python-boto3'
	'python-botocore'
	'python-django'
	'python-django-modelcluster'
	'python-django-taggit'
	'python-freezegun'
	'python-jinja'
	'python-markupsafe'
	'python-openpyxl'
	'python-pillow'
	'python-requests'
	'python-setuptools'
	'python-willow'
)
makedepends=('python-installer' 'python-wheel')
checkdepends=(
	'python-installer'
	'python-wheel'
)
license=('MIT')
arch=('any')
source=("https://github.com/${_name}/${_name}/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('5cd86c95d708c1d83a5fd2c5c4a388d9d3f802f7736c5ea27eb5b0e04ba6156c5810764ccd5967a67d9c7226aa0e44393f1c89e37d9157765b35da48c017fcf4')

build() {
	cd "${srcdir}/${_name}-${pkgver}"
	python -m build --wheel --no-isolation
}

package() {
	cd "${srcdir}/${_name}-${pkgver}"
	install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/$pkgname"
	python -m installer --destdir="$pkgdir" dist/*.whl
}
