# Maintainer: taotieren <admin@taotieren.com>

pkgbase=pdcom
pkgname=(pdcom)
pkgver=5.3.2
pkgrel=7
pkgdesc="The Data Logging Service (DLS) is a data logging system for EtherLab, that is capable of collecting, compressing and storing high-frequency realtime data. The goal is, to allow the user unlimited and performant access to the stored data."
arch=($CARCH)
url="https://gitlab.com/etherlab.org/pdcom"
license=('GPL-3.0-or-later')
provides=(${pkgname})
conflicts=(${pkgname})
replaces=()
depends=(
    expat
    gnutls
    libsasl
    python
    python-numpy
)
makedepends=(
    git
    cmake
    ninja
    #     doxygen
    systemd-libs
    pkgconf
    pybind11
    python-build
    python-installer
    python-wheel
    python-setuptools
)
checkdepends=(
    ctest)
backup=()
options=()
#install=${pkgname}.install
source=("${pkgbase}::git+${url}.git#tag=${pkgver}")
sha256sums=('830801ade083009f78d87852a7cd05cb42e8094e36a85137fd16ae9c7ed30906')

prepare() {
    git -C "${srcdir}/${pkgname}" clean -dfx
}

build() {
    cd "${srcdir}/${pkgbase}"
    cmake -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -Wno-dev \
        -B build \
        -G Ninja

    ninja -C build
    cd python
    python -m build --wheel --no-isolation
}

package() {
    DESTDIR="${pkgdir}" ninja -C "${srcdir}"/${pkgbase}/build install

    cd "${srcdir}"/${pkgbase}/python
    python -m installer --destdir="${pkgdir}" dist/*.whl
}
