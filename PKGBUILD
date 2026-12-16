# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-blacksheep
_name=${pkgname#python-}
pkgver=2.6.4
pkgrel=1
epoch=
pkgdesc="Fast web framework for Python asyncio"
arch=($CARCH)
url="https://github.com/Neoteroi/BlackSheep"
license=(MIT)
groups=()
provides=(${_name} ${pkgname})
conflicts=(${_name} ${pkgname})
depends=(
    python
    python-certifi
    python-cryptography
    python-defusedxml
    python-h11
    python-h2
    python-httptools
    python-itsdangerous
    python-jinja
    python-pydantic
    python-pyjwt
    python-websockets
    #AUR
    python-async-timeout
    python-essentials
    python-essentials-openapi
    python-guardpost
    python-opentelemetry-api
    python-opentelemetry-sdk
    python-rodi
)
makedepends=(
    git
    cython
    flake8
    mypy
    python-black
    python-flake8-black
    python-hatchling
    python-build
    python-installer
    python-wheel
    python-setuptools
)
checkdepends=(
    python-pytest
    python-pytest-asyncio
    python-pytest-cov
)
optdepends=()
options=()
source=("${_name}::git+${url}.git#tag=v${pkgver}")
noextract=()
sha256sums=('55c0a007f526afd7e1db74542e05445f234423d3cbe3dccdc9e843901cb248a2')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
    
    cd ${srcdir}/${_name}
    git cherry-pick -n 4c1395208bf3612ff2f03406dc2061b6fcf4d70b
    # 707 Fix messages.pyx
    git cherry-pick -n ac0ec67b770b7a8be5148b26ecb0e580b4bdb795
    git cherry-pick -n 6edc50b7c490cf455e0fb038b3b8908b94719a06
    git cherry-pick -n cc68f0443cf2a35550577a66a2e987ff8fc77ac9
}

build() {
    cd "${srcdir}/${_name}"
    
    make compile
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_name}"

    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
