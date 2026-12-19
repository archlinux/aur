# caelestia-lib

# Maintainer: Soramane <soramane32 at gmail dot com>

pkgname='caelestia-lib'
pkgver=0.0.4
pkgrel=1
pkgdesc='Shared C++ library for Caelestia'
arch=('x86_64' 'aarch64')
url='https://github.com/caelestia-dots/lib'
license=('GPL-3.0-only')
depends=(
    'qt6-base'
    'qt6-declarative'
    'ffmpeg'
    'wayland'
    'tomlplusplus'
    'gpu-screen-recorder'
)
optdepends=(
    'dart-sass: Discord theming'
    'dconf: GTK theming'
    'papirus-folders: folder icon theming'
)
makedepends=('git' 'cmake' 'ninja' 'qt6-wayland' 'wayland-protocols>=1.37')
provides=($pkgname)
conflicts=($pkgname-git)
_pkg="${pkgname}-v${pkgver}"
source=("${url}/releases/download/v${pkgver}/${_pkg}.tar.gz")
sha256sums=('88182f9b34002e4a41fbf644c57085fab1d6d99164022b56ccccbeb9ba29c413')

build() {
    cd "${srcdir}/${_pkg}"

    cmake -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=RelWithDebInfo \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DVERSION=$pkgver \
        -DGIT_REVISION="$(cat REVISION)" \
        -DDISTRIBUTOR="AUR (package: ${pkgname})"
    cmake --build build
}

package() {
    cd "${srcdir}/${_pkg}"

    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 LICENSE "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
}
