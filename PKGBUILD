# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-pyperscan
_name=${pkgname#python-}
pkgver=0.4.0
pkgrel=1
pkgdesc="An opinionated Python binding for Hyperscan focusing on easy of use and safety"
provides=(${pkgname})
conflicts=(${pkgname})
arch=($CARCH)
url="https://github.com/vlaci/pyperscan"
_pydeps=(
)
depends=(
    hyperscan
    'python'
    "${_pydeps[@]/#/python-}")
makedepends=(
    git
    clang
    simde
    'python-maturin'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
checkdepends=(
    python-pytest
)
license=('Apache-2.0 AND MIT')
options=(!debug !lto !strip)
source=(
    "${_name}::git+${url}.git#tag=v$pkgver"
    # "git+https://github.com/VectorCamp/vectorscan.git"
)
sha256sums=('0d6466e39741d02505ef4894632294f1dda9132a8840bf0d01d26ff34766e605')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
    # cd "${srcdir}/${_name}"
    # git submodule init
    # git config submodule.hyperscan-src/vectorscan.url "$srcdir/vectorscan"
    # git -c protocol.file.allow=always submodule update
}

build() {
    cd "${srcdir}/${_name}"
    export LIBCLANG_PATH=/usr/lib
    python -m build --wheel --no-isolation
}

check() {
	cd "${srcdir}/${_name}"

    local testdir="${srcdir}/pyperscan-check"
    python -m installer --destdir="${testdir}" dist/*.whl
    local site_packages
    site_packages="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
    export PYTHONPATH="${testdir}${site_packages}${PYTHONPATH:+:${PYTHONPATH}}"
	pytest -x
}

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -vDm0644 LICENSE-APACHE LICENSE-MIT -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
