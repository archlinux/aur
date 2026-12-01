# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: Aseem Athale <athaleaseem@gmail.com>

pkgname=python-weaviate-client
pkgver=4.25.1
pkgrel=1
_commit=112476f7
pkgdesc='A python native client for easy interaction with a Weaviate instance.'
arch=(any)
url='https://github.com/weaviate/weaviate-python-client'
license=(BSD-3-Clause)
depends=(python python-httpx python-validators python-authlib python-pydantic python-grpcio python-protobuf python-deprecation)
optdepends=(weaviate)
makedepends=(git python-build python-installer python-setuptools python-wheel python-setuptools-scm)
source=("$pkgname::git+$url#commit=${_commit}?signed")
sha256sums=('890b127498457307bcfe2cb7e87fbeb43fed88ff779cd8920e56ecc13bee66e2')
validpgpkeys=('968479A1AFF927E37D1A566BB5690EEEBB952194')

build() {
    cd "$pkgname"
    python -m build --wheel --no-isolation
}

package() {
    cd "$pkgname"
    python -m installer --destdir="$pkgdir" dist/*.whl
    local _site="$(python -c 'import site; print(site.getsitepackages()[0])')"
    install -d "$pkgdir/usr/share/licenses/$pkgname/"
    ln -s "$_site/weaviate_client-$pkgver.dist-info/licenses/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/"
}
