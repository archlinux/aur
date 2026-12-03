
# Maintainer: Donald Webster <fryfrog@gmail.com>

pkgname=python-ua-parser-builtins
_name=ua_parser_builtins
pkgver=202610
pkgrel=1
pkgdesc="The dataset of uap-core pre-compiled for use by ua-parser to decrease initialisation times."
arch=('any')
url="https://pypi.python.org/pypi/ua-parser-builtins"
license=('MIT')
makedepends=(python-installer python-wheel)
depends=('python' 'python-ua-parser')
source=("https://files.pythonhosted.org/packages/py3/${_name::1}/$_name/${_name//-/_}-$pkgver-py3-none-any.whl")
noextract=("*.whl")
sha256sums=('ed4b7c4c665323a5f4b2f118af86369412a9bb92e349a120f58f210127e30586')

package() {
  cd "$srcdir"
  python -m installer --destdir="$pkgdir" *.whl
}
