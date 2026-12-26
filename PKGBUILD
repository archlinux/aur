# caelestia-cli-git

# Maintainer: Soramane <soramane32 at gmail dot com>

_pkgname='caelestia-cli'
pkgname="$_pkgname-git"
pkgver=1.1.4.r6.g1f42851
pkgrel=2
pkgdesc='The official CLI for Caelestia'
arch=('x86_64' 'aarch64')
url='https://github.com/caelestia-dots/cli'
license=('GPL-3.0-only')
depends=(
    'caelestia-lib'
    'libstdc++'
    'libgcc'
    'glibc'

    # Qt modules
    'qt6-base'
    'qt6-wayland'
    'qt6-imageformats'

    # Terminal UI
    'ftxui'

    # Extra functionality
    'wl-clipboard'
    'xdg-utils'
    'cliphist'
    'fuzzel'
    'git'
)
optdepends=('caelestia-shell: shell control and screenshot function')
makedepends=('cmake' 'ninja')
provides=($_pkgname)
conflicts=($_pkgname)
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "${srcdir}/${pkgname}"
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cd "${srcdir}/${pkgname}"

    cmake -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=RelWithDebInfo \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DDISTRIBUTOR="AUR (package: $pkgname)"
    cmake --build build
}

package() {
    cd "${srcdir}/${pkgname}"

    DESTDIR="$pkgdir" cmake --install build
}
