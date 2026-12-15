# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-ubi-reader
_name=${pkgname#python-}
pkgver=0.8.16
pkgrel=1
pkgdesc="Extract files from UBI and UBIFS images"
provides=(${pkgname})
conflicts=(${pkgname})
arch=('any')
url="https://github.com/onekey-sec/ubi_reader"
_pydeps=(
    cryptography 
    lzallright 
    zstandard 
)
depends=(
    'python'
    "${_pydeps[@]/#/python-}"
)
makedepends=(
    git
    'python-poetry-core'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
checkdepends=(
    python-pytest
    python-pytest-cov
)
optdepends=()
license=('GPL-3.0-or-later')
source=("${_name}::git+${url}.git#tag=$pkgver")
sha256sums=('1431e0d43080e13d557ae5fd40930b5f2a4292bed8193f7b3735e37cb9c53320')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
}

build() {
    cd "${srcdir}/${_name}"
    python -m build --wheel --no-isolation
}

check() {
	cd "${srcdir}/${_name}"

    export PYTHONPATH="${srcdir}/${_name}${PYTHONPATH:+:${PYTHONPATH}}"
	pytest -x
}

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
