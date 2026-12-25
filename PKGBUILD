# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Kef Schecter <furrykef@gmail.com>
# Contributor: Mr.Smith1974

_name=cytopia
pkgname="${_name}-git"
pkgver=r2871.c70bbce3
pkgrel=2
pkgdesc='A city building simulation game'
arch=('x86_64')
url='https://www.cytopia.net/'
license=('GPL-3.0-only')
provides=("${_name}")
conflicts=("${_name}")
depends=('glibc' 'libgcc' 'libstdc++' 'libnoise' 'sdl2' 'sdl2_image' 'sdl2_ttf' 'zlib')
makedepends=('git' 'cmake')

source=('git+https://github.com/CytopiaTeam/Cytopia.git')
sha256sums=('SKIP')

pkgver() {
    cd Cytopia
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd Cytopia
    mkdir -p build
    cd build

    ### NOTE
    # In the future we should use CMAKE_INSTALL_PREFIX=/usr
    # However, as of 2024-04-16, this does not work as expected.
    #
    #-DCMAKE_INSTALL_PREFIX=/opt/"${_name}" \
    #-DCMAKE_BUILD_TYPE=Release \
    cmake .. \
        -DCMAKE_INSTALL_PREFIX=/usr/lib/"${_name}" \
        -DCMAKE_CXX_FLAGS='-Wno-unused-result' \
        -Wno-dev
    cmake --build .
}

check() {
    cd Cytopia/build
    ctest
}

package() {
    cd Cytopia/build
    DESTDIR="$pkgdir" cmake --build . --target install

    ### REMOVE next lines once installing to /usr works correctly
    #ln -sf "/opt/${_name}/Cytopia" "$pkgdir/usr/bin/${_name}"
    mkdir -p "$pkgdir/usr/bin"
    ln -sf "/usr/lib/${_name}/Cytopia" "$pkgdir/usr/bin/${_name}"
}

