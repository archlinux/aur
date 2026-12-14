# Maintainer: J. Nathanael Philipp (jnphilipp) <jnathanael@philipp.land>

pkgname=python-bikkuri
_pkg="${pkgname#python-}"
pkgver=0.4.2
pkgrel=1
pkgdesc="Calculate the surprisal of words in texts."
url="https://github.com/jnphilipp/bikkuri"
depends=('python')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-setuptools-rust')
license=('GPL-3.0-or-later')
arch=(x86_64 aarch64)
source=("$_pkg-$pkgver.tar.gz::${url}/archive/refs/tags/$pkgver.tar.gz")
sha512sums=("2291b12087df98dfb5fa3b4297dc4f6f83f725560af122484a461e801fab1c5360edd0c87f81b8714ba006fd254772585673c2bee233c837b412b2d139b8c010")

build() {
	cd $_pkg-$pkgver
    python -m build --wheel --no-isolation
}

check() {
	cd "${_pkg}-$pkgver"
	make test
}

package() {
	cd $_pkg-$pkgver
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
