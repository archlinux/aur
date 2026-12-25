# Maintainer:
# Contributor: mrxx <mrxx at cyberhome dot at>

pkgname=securefs
pkgver=2.0.0
pkgrel=2
pkgdesc="A filesystem in userspace (FUSE) with transparent encryption and decryption"
arch=('x86_64')
url='https://github.com/netheril96/securefs'
license=('MIT')
depends=('abseil-cpp' 'argon2' 'crypto++' 'fuse2' 'glibc'  'libgcc' 'libstdc++' 'protobuf' 'sqlite' 'uni-algo')
makedepends=('cmake' 'git' 'tclap')
source=("git+${url}.git?signed#tag=v${pkgver}")
sha256sums=('4ea9b00839651bdd526b99c26e11e25e9d8dad5b6365ecdfae56af86d60c5e51')
validpgpkeys=('7640E42D45792AEA634188EAB10AE9952D2E33D9') # Siyuan Ren <netheril96@gmail.com>

build() {
    local cmake_options=(
        -B build
        -S "${pkgname}"
        -W no-author
        -D CMAKE_BUILD_TYPE=None
        -D CMAKE_INSTALL_PREFIX=/usr
        -D SECUREFS_ENABLE_INTEGRATION_TEST=OFF
        -D SECUREFS_ENABLE_UNIT_TEST=OFF
        -D SECUREFS_USE_VCPKG=OFF
    )
    cmake "${cmake_options[@]}"
    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build

    cd "${pkgname}"
    install -Dm644 LICENSE.md -t "${pkgdir}/usr/share/licenses/${pkgname}"
    install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}
