# Maintainer: AakrishtSP <akrisht62@gmail.com>
pkgname=lwpe-ng-git
_pkgname=linux-wallpaperengine
pkgver=r796.142e424
pkgrel=2
pkgdesc="use steam's wallpaperengine on linux (community fork with pending upstream fixes)"
arch=('x86_64')
url="https://github.com/AakrishtSP/lwpe-ng"
license=('GPL-3.0-only')
depends=('lz4' 'ffmpeg' 'mpv' 'glfw' 'glew' 'freeglut' 'libpulse' 'libcups' 'at-spi2-core' 'nss' 'libxcomposite' 'libxdamage' 'nspr')
makedepends=('git' 'cmake' 'sdl2' 'glm' 'wayland-protocols' 'xorg-xrandr')
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-git" "linux-wallpaperengine-ng-git")
replaces=("linux-wallpaperengine-ng-git")
source=("${pkgname}::git+https://github.com/AakrishtSP/lwpe-ng.git#branch=main")
sha512sums=('SKIP')

pkgver() {
    cd "$pkgname"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$pkgname"
    git submodule update --init --recursive --depth 1
}

build() {
    cmake -B build -S "$pkgname" \
        -DCMAKE_BUILD_TYPE='Release' \
        -DCMAKE_INSTALL_PREFIX="/opt/${_pkgname}" \
        -Wno-dev \
        -DCMAKE_CXX_FLAGS="-ffat-lto-objects -Wno-builtin-macro-redefined" \
        -DCMAKE_C_FLAGS="-Wno-builtin-macro-redefined"
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -d -m755 "${pkgdir}/usr/bin"
    cat > "${pkgdir}/usr/bin/${_pkgname}" << EOF
#!/bin/bash
export LD_LIBRARY_PATH="/opt/${_pkgname}/lib:\$LD_LIBRARY_PATH"
cd /opt/${_pkgname}; exec ./${_pkgname} "\$@"
EOF
    chmod +x "${pkgdir}/usr/bin/${_pkgname}"
    ln -s "${_pkgname}" "${pkgdir}/usr/bin/lwpe"
    ln -s "${_pkgname}" "${pkgdir}/usr/bin/lwpe-ng"
    chmod +x "${pkgdir}/opt/${_pkgname}/${_pkgname}"
}
