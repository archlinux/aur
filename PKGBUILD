# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname="python-petl"
_name="petl"
pkgver=1.8.2
pkgrel=1
pkgdesc="Python Extract Transform and Load Tables of Data"
arch=(any)
url="https://pypi.org/pypi/$_name"
license=('MIT')
depends=("python")
# upstream extras, none required
optdepends=("python-fastavro: avro files"
            "python-bcolz: bcolz ctables"
            "python-sqlalchemy: databases"
            "python-pytables: HDF5 files"
            "python-numexpr: HDF5 files"
            "cython: HDF5 files"
            "python-numpy: numpy arrays"
            "python-pandas: pandas dataframes"
            "python-aiohttp: HTTP sources"
            "python-requests: HTTP sources"
            "python-intervaltree: interval joins"
            "python-fsspec: remote sources"
            "python-smbprotocol: SMB sources"
            "python-whoosh: whoosh indexes"
            "python-xlrd: xls files"
            "python-xlwt: xls files"
            "python-openpyxl: xlsx files"
            "python-lxml: XPath")
makedepends=("python-build" "python-installer" "python-setuptools" "python-setuptools-scm" "python-wheel")
source=("https://files.pythonhosted.org/packages/source/${_name::1}/${_name//-/_}/${_name//-/_}-$pkgver.tar.gz")
b2sums=('1e280f4b37f2a2e758a44241b682dfc2a3e9dfa46c563fd29d5ccc0954ce7ebded0f975e7b05b16e13833a4c32fe2d71c1e4c2fd83c9c6b0dc147ad71b73cfe9')
options=("!strip")

build(){
 cd "${_name//-/_}-$pkgver"
 python -m build --wheel --no-isolation
}

package(){
 cd "${_name//-/_}-$pkgver"
 python -m installer --destdir="$pkgdir" dist/*.whl
}
