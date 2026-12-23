# Maintainer: Vitaliy VVS Star <vitaliy <dot> star <at> Gmail-DOT-Com>

pkgname=ssh-commander
pkgver=1.0.35
pkgrel=1
pkgdesc="CLI tool for executing commands over SSH on multiple servers"
arch=('any')
url="https://github.com/AthenaNetworks/ssh_commander"
license=('GPL-3.0-or-later')
depends=(openssh python python-requests)
makedepends=(python-build python-installer python-setuptools python-wheel git)
source=(git+"${url}".git#tag=v"${pkgver}"?signed)
sha256sums=('54db9eef10011d75051abf2368461fc27f0f5bf2e7ec90815bc2c4421eb1891c')

prepare() {
    # Clean out old wheels etc.
    git -C "${pkgname}" clean -dfx
}

build() {
    cd ${pkgname}
    make
    python -m build --wheel --no-isolation
}

check() {
    make -C ${pkgname} test
}

package() {
    cd ${pkgname}
    python -m installer --destdir="$pkgdir" dist/*.whl
}
