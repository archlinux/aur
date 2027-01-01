# Maintainer: Luis Martinez <aur at lmartinez dot dev>
# Contributor: Alexandre Bury <alexandre.bury@gmail.com>

_name=deltalake
pkgname="python-${_name}"
pkgver=1.8.0
pkgrel=1
pkgdesc="Native Delta Lake Python binding based on delta-rs with Pandas integration"
arch=(x86_64)
url="https://github.com/delta-io/delta-rs"
license=(MIT)
depends=(python python-pyarrow)
options=(!lto !debug)
optdepends=('python-pandas: for interoperability with pandas frames'
            'python-pyspark: for spark integration')
makedepends=(python-build python-installer python-wheel python-maturin)
source=("$pkgname-$pkgver.tar.gz::https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
b2sums=('ed60ca72acbf24a808f1148ca716562a00f1eddf0ea1214d940e0c1de263945d8f4900ea3e7940b2faf8edee2710fb7ddeca8c621467419b5a88b700cf071a6d')

prepare() {
    cd "$_name-$pkgver"
    sed -i '/profile/s/dev/release/' pyproject.toml
    cargo fetch --locked --target host-tuple
}

build() {
    cd "$_name-$pkgver"
    python -m build --wheel --no-isolation
}

# TODO: check() function

package() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 python/README.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 python/LICENSE.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
}
