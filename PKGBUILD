# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
_name=pybufrkit
pkgname=python-${_name}
pkgver=0.2.26
pkgrel=1
pkgdesc="Pure Python toolkit to work with WMO BUFR messages"
arch=(any)
url=https://github.com/ywangd/pybufrkit
license=(MIT)
depends=(
    python-bitstring
    python-six
)
makedepends=(
    python-build
    python-installer
    python-setuptools
)
checkdepends=(python-pytest)
source=($_name-$pkgver.tar.gz::https://github.com/ywangd/$_name/archive/refs/tags/v$pkgver.tar.gz)
b2sums=('dd2a677f66851c0f12da610f92b73940db3cbdb238edc146fa9655846054d521e4833092bfd84b44632f8f1df3e626ebba2742c84e975b2a86da81b9f72814a3')

prepare() {
    sed -i 's/pytest-runner//' $_name-$pkgver/setup.py
}

build() {
    cd $_name-$pkgver
    python -m build --wheel --no-isolation
}

check() {
    cd $_name-$pkgver
    python -m venv --system-site-packages test-env
    test-env/bin/python -m installer dist/*.whl
    rm -rf $_name
    test-env/bin/python -P -m pytest -o addopts="" -v
}

package() {
    cd $_name-$pkgver
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
