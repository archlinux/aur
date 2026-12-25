# Maintainer: devome <evinedeng@hotmail.com>
# Contributor: Weitian Leung <weitianleung[at]gmail[dot]com>

_pkgname=pywpsrpc
pkgname="python-${_pkgname}"
pkgver=2.5.0
pkgrel=1
# Pinned wpsrpc-sdk submodule commit (recorded by the matching upstream release tag).
# It carries the WPS RPC headers plus the reference librpc*api_wpsqt.so files
# that are used for linking when no system WPS Office is installed.
_sdkcommit=4c24464a9c0189443108be0996ee1cc4ad6545dd
pkgdesc="Python bindings for WPS Office RPC (Linux only)"
arch=('x86_64')
url="https://github.com/timxx/${_pkgname}"
license=('MIT')
depends=('python' 'qt5-base' 'wps-office')
makedepends=('sip' 'qt5-base')
source=("${_pkgname}-${pkgver}.tar.gz::https://github.com/timxx/${_pkgname}/archive/refs/tags/v${pkgver}.tar.gz"
        "wpsrpc-sdk-${_sdkcommit}.tar.gz::https://github.com/timxx/wpsrpc-sdk/archive/${_sdkcommit}.tar.gz")
sha256sums=('fe9b14c69fe0653e7dbaa2824c28a6d7245c2f6538a426063493f00b1a237b01'
            '18051bb8be8d5d7d84f2da960a174b2cf2a18a00f9c5048cc49f1ce1b656d431')

prepare() {
    cd "${_pkgname}-${pkgver}"
    # archive tarballs only contain an empty submodule directory
    rm -rf wpsrpc-sdk
    mv "${srcdir}/wpsrpc-sdk-${_sdkcommit}" wpsrpc-sdk
}

build() {
    cd "${_pkgname}-${pkgver}"
    sip-build --verbose
}

package() {
    cd "${_pkgname}-${pkgver}/build"
    # -j1: sip-distinfo hashes the installed .sip files, a parallel install
    # races with it and fails on the not-yet-copied ones
    make INSTALL_ROOT="${pkgdir}" -j1 install

    python -m compileall -q -d / "${pkgdir}/usr/lib"
    python -O -m compileall -q -d / "${pkgdir}/usr/lib"

    install -Dm644 "../LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
