# Maintainer: Michał Walenciak <michalwalenciak@gmail.com>
# Maintainer: Wojciech Kucjas <wojciech.kucjas@gmail.com>
pkgname=rdhm-monitor
pkgver=0.3.0
pkgrel=1
pkgdesc='Remote Disc Health Monitor - Monitor GUI'
arch=('x86_64')
license=('GPL-3.0-or-later')
url='https://github.com/Kicer86/RemoteDiskHealthMonitor'
depends=('qt6-declarative' 'qt6-svg' 'avahi' 'hicolor-icon-theme')
makedepends=('cmake' 'gcc' 'git' 'qt6-base' 'qt6-declarative' 'avahi')
_pkgsrc="RemoteDiskHealthMonitor-$pkgver"
_cpp_restapi_commit='d440c5ac83b4dda821a2679e4f6c4330cc4875d9'
_googletest_commit='52eb8108c5bdec04579160ae17225d66034bd723'
_nlohmann_json_commit='f534f4f75e12893716ea688679aeb768bff426c4'
_qtzeroconf_commit='81701d6a92d09a9ae091e755a55079f647f5f46c'
source=(
    "${_pkgsrc}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
    "cpp_restapi::git+https://github.com/Kicer86/cpp_restapi.git#commit=${_cpp_restapi_commit}"
    "googletest::git+https://github.com/google/googletest.git#commit=${_googletest_commit}"
    "nlohmann-json::git+https://github.com/nlohmann/json.git#commit=${_nlohmann_json_commit}"
    "QtZeroConf::git+https://github.com/jbagg/QtZeroConf.git#commit=${_qtzeroconf_commit}"
)
sha256sums=('39010629e5653f7a5210f41935a91dbb5cd30640251ac642daf4f79e2b33c2da'
            'c9f2c912819ef3a22ccfecd2f0baf810c8d3d1ee9d058e6e53d2ae090b4b26c4'
            '3a8fea2f310f73e090dbf10dc16260ab959cccf77bc5482f453d1f4bc3af4bcb'
            'b54f5726cfffd9d23e2552cd6a492bce24a443508233e9f6d041a59a35701e81'
            'f7dd339be75651d453f2c9c1064e875a9389f064834e4b372e51561a077fb59a')

prepare() {
    cd "$srcdir/$_pkgsrc"

    rm -rf external/cpp_restapi external/googletest external/nlohmann-json external/QtZeroConf
    cp -a "$srcdir/cpp_restapi" external/cpp_restapi
    cp -a "$srcdir/googletest" external/googletest
    cp -a "$srcdir/nlohmann-json" external/nlohmann-json
    cp -a "$srcdir/QtZeroConf" external/QtZeroConf
}

build() {
    cmake -B build -S "$srcdir/$_pkgsrc" \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_AGENT=OFF \
        -DBUILD_MONITOR=ON
    cmake --build build --target monitor
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
