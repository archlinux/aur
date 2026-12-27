# Maintainer: Cyril <cyrwae[at]hotmail[dot]com>
pkgname=python-odfdo
_name=${pkgname#python-}
pkgver=3.28.0
pkgrel=1
pkgdesc="Python3 library implementing the ISO/IEC 26300 OpenDocument Format standard."
arch=('any')
url="https://github.com/jdum/odfdo"
license=('Apache-2.0')
depends=(python-lxml)
makedepends=(python-build python-installer python-wheel python-uv-build)
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
sha512sums=('f204ff591e2c9418b92efe4a0a09b4fbc1f042002ce1c7f3b1a7cab7c58dd1690201d52cb53c285b9312cb05454d71cf3bcb13db49a8e36cc57e8101ec52ff55')

prepare() {
    cd "$_name-$pkgver"
    # Upstream caps the backend at <0.14.0, but 0.14.0 produces an identical wheel
    sed -i 's/uv_build>=0\.12\.0,<0\.14\.0/uv_build>=0.12.0,<0.15.0/' pyproject.toml
}

build() {
    cd "$_name-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
