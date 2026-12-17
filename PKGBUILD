# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-unblob
_name=${pkgname#python-}
pkgver=26.6.4
pkgrel=1
pkgdesc="Extract files from any kind of container formats"
provides=(${pkgname})
conflicts=(${pkgname})
arch=($CARCH)
options=(!debug)
url="https://github.com/onekey-sec/unblob"
_pydeps=(
    arpy
    attrs
    click
    cryptography
    dissect.cstruct
    lark
    lief
    lz4
    lzallright # AUR
    lzfse
    plotext
    pluggy
    pytest
    pydantic
    pyfatfs
    pymdown-extensions
    pyperscan
    magic
    rarfile
    rich
    structlog
    treelib
    ubi-reader # AUR
    pyzstd
    # zstandard
)
depends=(
    jefferson # AUR

    'python'
    "${_pydeps[@]/#/python-}"
)
makedepends=(
    git
    'python-maturin'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
checkdepends=(
    7zip
    # e2fsprogs
    # sasquatch
    python-pexpect
    python-psutil
    python-pytest
    python-pytest-cov
)
optdepends=()
license=('MIT')
options=(!debug !lto !strip)
source=("${_name}::git+${url}.git#tag=$pkgver")
sha256sums=('1661e27582b46b902dd4816b51ffd603d2f45ce73d63b0ae019a8b927f3aceec')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
}

build() {
    cd "${srcdir}/${_name}"
    python -m build --wheel --no-isolation
}

check() {
	cd "${srcdir}/${_name}"

    local testdir="${srcdir}/unblob-check"
    python -m installer --destdir="${testdir}" dist/*.whl
    local site_packages
    site_packages="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
    export PYTHONPATH="${testdir}${site_packages}${PYTHONPATH:+:${PYTHONPATH}}"
    pytest -o addopts='' -k 'not test_all_handlers' \
        --ignore=tests/test_processing_suffixes.py
}

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -vDm0644 *.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
    install -Dm0644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
