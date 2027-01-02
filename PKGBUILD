# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname="python-degiro-connector"
_name="degiro_connector"
pkgver=4.0.0
pkgrel=2
pkgdesc="Yet another library to access Degiro's API"
url="https://github.com/Chavithra/degiro-connector"
license=("BSD-3-Clause")
arch=("any")
provides=("degiro-connector")
depends=("python"
         "python-isodate"
         "python-pydantic"
         "python-pyotp"
         "python-requests")
optdepends=("python-cyclopts: degiro-connector CLI"
            "python-jmespath: degiro-connector CLI"
            "python-rich: degiro-connector CLI"
            "python-polars: quotecast support")
makedepends=("python-build" "python-installer" "python-setuptools")
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
b2sums=('d96d306c62a0f7251c2c3e35940845a38b1e0d4d2fb802b2f195cc4d15854d1b8dc8bfbf9b6ff49530c99dae7845642cb168fa8605e7b1a8f96fcb1743904f7e')
options=("!strip")

build(){
 cd "$_name-$pkgver"
 python -m build --wheel --no-isolation
}

package(){
 cd "$_name-$pkgver"
 python -m installer --destdir="$pkgdir" dist/*.whl
 install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
