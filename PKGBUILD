# caelestia-cli

# Maintainer: Soramane <soramane32 at gmail dot com>

pkgname='caelestia-cli'
pkgver=2.0.0
pkgrel=1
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
provides=($pkgname)
conflicts=("$pkgname-git")
_pkg="${pkgname}-v${pkgver}"
source=("${url}/releases/download/v${pkgver}/${_pkg}.tar.gz")
sha256sums=('847aaba73e8b6d9fdaa2dfccf413e302d6a01bac2b53bbbcf4bc1e909f21702c')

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
