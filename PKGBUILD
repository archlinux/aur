# Maintainer: awaae001 <awaae001 at qq dot com>

_pkgname=fcitx5-input-counter
pkgname=${_pkgname}-git
pkgver=0.3.1.r1.g2268872
pkgrel=1
pkgdesc='Fcitx 5 addon that records character input statistics (git version)'
arch=('x86_64')
url='https://github.com/awaae001/fcitx5-input-counter'
license=('MIT')
install=fcitx5-input-counter.install
depends=(
    'fcitx5>=5.1.13'
    'glibc'
    'hicolor-icon-theme'
    'icu'
    'libgcc'
    'libstdc++'
    'qt6-base'
    'sqlite'
)
makedepends=(
    'cmake'
    'gettext'
    'git'
    'ninja'
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_pkgname"
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cmake \
        -S "$_pkgname" \
        -B build \
        -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DBUILD_TESTING=ON
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 \
        "$_pkgname/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
