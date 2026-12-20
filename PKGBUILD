# Maintainer: Ammar Syamil <ammarsyamil057@gmail.com>

pkgname=hyprlarp
pkgver=1.0.0
pkgrel=1
pkgdesc="Synchronized video rendering across Kitty terminals on Hyprland"
arch=('x86_64')
url="https://github.com/AmmarSyamil/HyprLarp"
license=('MIT')

depends=(
    'qt6-base'
    'ffmpeg'
    'opencv'
    'simdjson'
    'hyprland'
    'kitty'
    'gcc-libs'
    'glibc'
)

makedepends=(
    'cmake'
    'nlohmann-json'
)

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('4f8834e2f514062a84d7c0f28b2d0465f01b0adf99c06856abba799c65ecad44')

build() {
    cmake -S "${srcdir}/HyprLarp-${pkgver}" \
          -B "${srcdir}/build" \
          -DCMAKE_BUILD_TYPE=Release \
          -DCMAKE_INSTALL_PREFIX=/usr \
          -DBUILD_TESTING=ON

    cmake --build "${srcdir}/build"
}

check() {
    ctest --test-dir "${srcdir}/build" \
          --output-on-failure
}

package() {
    DESTDIR="${pkgdir}" cmake --install "${srcdir}/build"

    install -Dm644 \
        "${srcdir}/HyprLarp-${pkgver}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
