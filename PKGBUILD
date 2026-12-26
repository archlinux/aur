# Maintainer: AlphaJack <alphajack at tuta dot io>

pkgname="python-degiro-connector"
_name="degiro_connector"
pkgver=3.1.0
pkgrel=1
pkgdesc="Yet another library to access Degiro's API"
url="https://github.com/Chavithra/degiro-connector"
license=("BSD-3")
arch=("any")
provides=("degiro-connector")
depends=("python"
         "python-grpcio"
         "python-onetimepass"
         "python-pandas"
         "python-protobuf"
         "python-requests"
         "python-wrapt")
makedepends=("python-build" "python-installer" "python-wheel" "python-setuptools")
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
b2sums=('0c82ec90b45f4094f1fb9a4799f8ab499ee9c2a103b07876132b073b59d3351a7417723f2d69d5e25172c086db6323f57806978ca25b89e83763d82e40db6421')
options=("!strip")

build(){
 cd "$_name-$pkgver"
 python -m build --wheel --no-isolation
}

package(){
 cd "$_name-$pkgver"
 python -m installer --destdir="$pkgdir" dist/*.whl
}
