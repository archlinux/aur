# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-unblob
_name=${pkgname#python-}
pkgver=26.11.26
pkgrel=1
pkgdesc="Extract files from any kind of container formats"
provides=(${pkgname} ${_name})
conflicts=(${pkgname} ${_name})
arch=($CARCH)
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
    zstandard
)
depends=(
    jefferson # AUR
    'python'
    "${_pydeps[@]/#/python-}"
)
makedepends=(
    git
    git-lfs
    'python-maturin'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
checkdepends=(
    7zip
    unrar
    python-pexpect
    python-psutil
    python-pytest
    python-pytest-cov
)
optdepends=()
license=('MIT')
options=(!debug !lto)
source=("${_name}::git+${url}.git#tag=$pkgver")
sha256sums=('df2f6059695ed820c8027941fd88e8ed14adb98d197881191b2ce0ac3eaee7ad')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
    git -C "${srcdir}/${_name}" lfs install --local
    git -C "${srcdir}/${_name}" config lfs.url "${url}.git/info/lfs"
    git -C "${srcdir}/${_name}" lfs pull
    git -C "${srcdir}/${_name}" lfs checkout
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
    # test_all_handlers / test_processing_suffixes require external extraction
    # tools (sasquatch, custom e2fsprogs, partclone, unar, ...) that are not
    # packaged for Arch; upstream installs them via Debian-only install-deps.sh
    pytest -o addopts='' -k 'not test_all_handlers' \
        --ignore=tests/test_processing_suffixes.py
}

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -vDm0644 *.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
    install -Dm0644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
