# Maintainer: ammarsyamil057@gmail.com

pkgname=hyprlarp
pkgver=0.1.2
pkgrel=1
pkgdesc="Hyprland terminal video viewer with adaptive dynamic layout."
arch=('x86_64')
url="https://github.com/AmmarSyamil/HyprLarp"
license=('MIT')

depends=(
    'qt6-base'
    'ffmpeg'
    'opencv'
    'simdjson'
    'sh4lt'
    'hyprland'
    'kitty'
    'gcc-libs'
    'glibc'
)

makedepends=(
    'cmake'
    'pkgconf'
    'nlohmann-json'
)

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('c3451c69bfc720e0d50e76271f53677912f248324a3a0fa34c98e787c658dbb6')

build() {
    cmake -S "${srcdir}/HyprLarp-${pkgver}" \
          -B "${srcdir}/build" \
          -DCMAKE_BUILD_TYPE=Release

    cmake --build "${srcdir}/build" --target hyprlarp
}

package() {
    install -Dm755 \
        "${srcdir}/build/main/hyprlarp" \
        "${pkgdir}/usr/bin/HyprLarp"
}
