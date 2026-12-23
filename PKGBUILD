# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-aerospike
_name=${pkgname#python-}
pkgver=20.0.0
pkgrel=1
pkgdesc="Aerospike Client Library for Python"
provides=(${pkgname})
conflicts=(${pkgname})
arch=($CARCH)
url="https://github.com/aerospike/aerospike-client-python"
depends=(
    glibc
    libyaml
    openssl
    zlib
    python
)
_pymakedeps=(
    versioningit
    parver
)
makedepends=(
    git
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
    "${_pymakedeps[@]/#/python-}"
)
optdepends=()
license=('Apache-2.0')
source=(
    "${_name}::git+${url}.git#tag=$pkgver"
    "aerospike-client-c::git+https://github.com/aerospike/aerospike-client-c.git"
    "common::git+https://github.com/aerospike/aerospike-common.git"
    "mod-lua::git+https://github.com/aerospike/aerospike-mod-lua.git"
    "lua::git+https://github.com/aerospike/lua.git"
)
sha256sums=('2cce41d14e07b369e61d13abfeb87e0b989d35eab567629ff46abe305b19fc91'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
    cd ${srcdir}/${_name}
    sed -i -E '/versioningit|parver/s/==[0-9][^"]*//' pyproject.toml
    sed -i '/extra_compile_args.append("-Werror")/d' setup.py
    
    git submodule init
    git config submodule.aerospike-client-c.url "$srcdir/aerospike-client-c"
    git -c protocol.file.allow=always submodule update
    cd ${srcdir}/${_name}/aerospike-client-c
    git submodule init
    git config submodule.modules/common.url "$srcdir/common"
    git config submodule.modules/mod-lua.url "$srcdir/mod-lua"
    git config submodule.modules/lua.url "$srcdir/lua"
    git -c protocol.file.allow=always submodule update
}

build() {
    cd "${srcdir}/${_name}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -Dm0644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
