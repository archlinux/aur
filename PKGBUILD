# Maintainer: WaiRo <wairo at cock dot li>
_pkgname="vibra"
pkgname="$_pkgname-git"
pkgver=0.1.0.r5.g59cfe94
pkgrel=2
pkgdesc='A library and CLI tool for music recognition using the unofficial Shazam API'

arch=('x86_64' 'aarch64')
url="https://github.com/BayernMuller/$_pkgname"
license=('GPL-3.0-only')

depends=(
    'curl'
    'glibc'
    'libgcc'
    'libstdc++'
)
makedepends=(
    'cmake'
    'git'
)
optdepends=(
    'ffmpeg: support for audio formats other than WAV'
)

provides=("$_pkgname")
conflicts=("$_pkgname")

source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$_pkgname"
    git describe --long --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cd "$srcdir/$_pkgname"
    cmake -B build \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX='/usr' \
        -DBUILD_TESTING=OFF \
        -Wno-dev
    cmake --build build
}

package() {
    cd "$srcdir/$_pkgname"
    DESTDIR="$pkgdir" cmake --install build
}
