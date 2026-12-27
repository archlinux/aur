# Maintainer: Cyril Waechter <cyril[at]biminsight[dot]ch>
pkgname=python-specklepy
pkgver=2026.9.4
pkgrel=1
pkgdesc="The Python SDK for Speckle"
arch=('any')
url="https://github.com/specklesystems/specklepy"
license=('Apache')
depends=(python-attrs python-deprecated python-gql python-httpx python-opentelemetry-api python-pydantic python-pydantic-settings python-ujson python-urllib3)
makedepends=(python-build python-installer python-wheel python-hatchling python-hatch-vcs)
_name=${pkgname#python-}
source=(https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz)
sha256sums=('295d854d14b268579f9184012999d269e610f25f738b7d754491fd9a0b72719a')

build() {
    cd $_name-$pkgver
    python -m build --wheel --no-isolation
}

package() {
    cd $_name-$pkgver
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
