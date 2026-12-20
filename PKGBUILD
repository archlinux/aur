# Maintainer: Michael Schubert <mschu.dev at gmail> github.com/mschubert/PKGBUILDs
pkgname=python-bioservices
_name=${pkgname#python-}
pkgver=1.16.1
pkgrel=1
pkgdesc="Access biological web services through a Python interface"
arch=('any')
license=('GPL-3.0-only')
url="https://github.com/cokelaer/bioservices"
makedepends=(python-build python-installer python-poetry-core)
depends=(
    'python-click'
    'python-platformdirs'
    'python-colorlog'
    'python-matplotlib'
    'python-easydev'
    'python-tqdm>=4.67.1'
    'python-rich-click>=1.8.5'
    'python-beautifulsoup4>=4.12.3'
    'python-grequests'
    'python-requests'
    'python-lxml'
    'python-requests-cache'
    'python-wrapt'
    'python-xmltodict'
    'python-pandas'
    'python-numpy'
)
source=(https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz)
sha256sums=('863bea8fd44e074702bbf8a518ff8ce15925df41101e6a1cd7b3a2a0936dd034')

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
