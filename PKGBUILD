# Maintainer: Nikolas Koesling <nikolas@koesling.info>

pkgname=python-json-cmd-server
_name=json-command-server
pkgver=2.0.0
pkgrel=1
pkgdesc="Library for creating a json based server/client application"
url="https://gitlab.com/NikolasK-source-pythonlib/json-command-server"
license=('LGPL-3.0-or-later')
arch=('any')
depends=('python>=3.13' 'python-cryptography' 'python-spake2')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=("git+${url}.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
    cd "$_name"
    python -m build --wheel --no-isolation
}

check() {
    cd "$_name"
    python -m pytest test
}

package() {
    cd "$_name"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
