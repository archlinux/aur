# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-torrent-tool
_name=${pkgname#python-}
_name=${_name//-/_}
pkgver=0.0.5
pkgrel=1
epoch=
pkgdesc="torrent tool."
arch=('any')
url="https://pypi.org/project/${_name}"
license=(MIT)
groups=()
provides=(${pkgname})
conflicts=(${pkgname})
depends=(
    python
)
makedepends=(
    python-poetry
    python-build
    python-installer
    python-wheel
    python-setuptools)
options=('!strip' '!debug')
source=("${_name}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
noextract=()
sha256sums=('147358c1c7569d45c4c7fcf3c3c4feb3e1a74e3f10d91fbe45d4712ed0831acc')

build() {
    cd "${srcdir}/${_name}-${pkgver}"
    rm -rf LICENSE
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_name}-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
}
