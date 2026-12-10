# Maintainer: Blaadick <https://blaadick.blaadworks.org/>

_architectures=("i686-w64-mingw32" "x86_64-w64-mingw32")

pkgname="mingw-w64-spirv-cross"
pkgver="1.4.363.0"
pkgrel=1
epoch=1
pkgdesc="A tool and library for parsing and converting SPIR-V to other shader languages (mingw-w64)"
arch=("any")
url="https://github.com/KhronosGroup/SPIRV-Cross/"
license=("Apache")
depends=("mingw-w64-crt")
makedepends=("mingw-w64-cmake")
options=("!strip" "!buildflags" "staticlibs")
source=("spirv-cross-$pkgver.tar.gz::${url}archive/refs/tags/vulkan-sdk-$pkgver.tar.gz")
sha256sums=("f708982e88b763ef5b0394ed468fc2c3628f68cdab89f2e7a946cd628c04e721")

build() {
    cd "SPIRV-Cross-vulkan-sdk-$pkgver"

    for _arch in ${_architectures[@]}; do
        $_arch-cmake \
            -B "build-$_arch" \
            -S . \
            -DCMAKE_BUILD_TYPE=Release \
            -DSPIRV_CROSS_SHARED=ON \
            -DSPIRV_CROSS_CLI=OFF \
            -DCMAKE_POLICY_VERSION_MINIMUM=3.5

        cmake --build "build-$_arch" --parallel
    done
}

package() {
    cd "SPIRV-Cross-vulkan-sdk-$pkgver"

    for _arch in ${_architectures[@]}; do
        cmake --install "build-$_arch" --prefix "$pkgdir/usr/$_arch"
    done
}
