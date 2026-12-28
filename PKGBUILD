# Maintainer: Skiftsu <skiftsuemail at proton dot me>
pkgname=waoden-git
pkgver=0.2.0.r0.gf4d7710
pkgrel=1
pkgdesc="Desktop GUI client for managing Linux packages"
arch=('x86_64')
url="https://github.com/Skiftsu/waoden"
license=('GPL-3.0-or-later')
depends=(
    'cmark-gfm'
    'fontconfig'
    'glib2'
    'libarchive'
    'libgcc'
    'libqtxdg'
    'libstdc++'
    'man'
    'nvtop>=3.3.2'
    'qcoro'
    'qt6-base>=6.10'
    'qt6-declarative'
    'qt6-svg'
    'resvg'
    'syntax-highlighting'
    'yaml-cpp'
    'zlib'
)
makedepends=(
    'git'
    'cmake>=4.0'
    'ninja'
    'qt6-tools'
)
provides=("waoden")
conflicts=('waoden')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$pkgname"
    local version
    if version=$(git describe --tags --long --match 'v[0-9]*'); then
        printf '%s\n' "${version#v}" | sed 's/-\([0-9]\+\)-g/.r\1.g/;s/-/./g'
    else
        version=$(sed -n 's/.*APP_VERSION = "\([^"]*\)".*/\1/p' Source/Common/AppConstants.h)
        printf '%s.r%s.g%s\n' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
    fi
}

build() {
    cmake -B build -S "$srcdir/$pkgname" \
        -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DBUILD_TESTING=OFF \
        -DCMAKE_SKIP_INSTALL_RPATH=ON \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
