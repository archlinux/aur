# Maintainer: Will Handley <wh260@cam.ac.uk> (aur.archlinux.org/account/wjhandley)
pkgname=python-zuko
_name=${pkgname#python-}
pkgver=1.6.0
pkgrel=1
pkgdesc="Normalizing flows in PyTorch"
arch=(any)
url="https://github.com/probabilists/zuko"
license=(MIT)
depends=(python python-numpy python-pytorch)
makedepends=(python-build python-installer python-setuptools python-wheel)
checkdepends=(python-pytest)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('4fe5d775c86494fe0353160cedab2374cd8badf72d9e3334b0a58dc6b51244f3')

build() {
    cd "$_name-$pkgver"
    python -m build --wheel --no-isolation
}

check() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$PWD/test-site" dist/*.whl
    local _purelib=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
    PYTHONPATH="$PWD/test-site$_purelib" python -P -m pytest tests
}

package() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
