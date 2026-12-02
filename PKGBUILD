# Maintainer: Romain Labolle <ravomavain@gmail.com>

pkgname=python-ntc-templates
_name=ntc_templates
pkgver=9.4.1
pkgrel=1
pkgdesc="TextFSM templates for parsing show commands of network devices"
url="https://github.com/networktocode/ntc-templates"
license=('Apache-2.0')
arch=('any')
depends=(
    python-textfsm
)
makedepends=(
    python-build
    python-installer
    python-poetry-core
)
source=("https://github.com/networktocode/ntc-templates/releases/download/v${pkgver}/${_name}-${pkgver}.tar.gz")
sha512sums=('0818595de1b069656218ae9688e282194dec292e818766d573ff8d322de322bb8ab1ff38a19dd287300b9b0087c2cc7f83ea791ceca103bb24639f5b81ef46fb')

build() {
    cd $_name-$pkgver
    python -m build --wheel --no-isolation
}

package() {
    cd $_name-$pkgver
    python -m installer --destdir="$pkgdir" dist/*.whl
}
