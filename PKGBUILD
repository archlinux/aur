# maintainer: verse <versedev.store@proton.me>
_pkgname=ClakIME
pkgname=clak
pkgver=0.10.1
pkgrel=1
pkgdesc="Fast and highly stable Vietnamese input method for Fcitx5 and IBus"
arch=('x86_64' 'aarch64')
url="https://github.com/versenilvis/ClakIME"
license=('0BSD')
depends=('hicolor-icon-theme' 'libinput' 'systemd-libs')
makedepends=('cmake' 'ninja' 'extra-cmake-modules' 'fcitx5' 'ibus' 'rust' 'cargo')
optdepends=(
    'fcitx5: Fcitx5 input method framework support'
    'ibus: IBus input method framework support'
)
provides=('clak' 'fcitx5-clak')
conflicts=('clak-bin' 'fcitx5-clak')
options=('!debug')
install=clak.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('SKIP')

build() {
    cd "$srcdir"
    cd "$_pkgname-$pkgver" 2>/dev/null || cd "$pkgname-$pkgver" 2>/dev/null || cd *-"$pkgver"
    cmake -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DRELEASE_DIST=ON \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build -j"$(nproc)"
}

package() {
    cd "$srcdir"
    cd "$_pkgname-$pkgver" 2>/dev/null || cd "$pkgname-$pkgver" 2>/dev/null || cd *-"$pkgver"
    DESTDIR="$pkgdir" cmake --install build
}
