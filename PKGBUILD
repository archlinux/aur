pkgname=nash-shell-git
pkgver=0.2.0.r26.gadd5194
pkgrel=1
pkgdesc='A customizable Unix shell with a native prompt and interactive editing (development version)'
arch=('x86_64')
url='https://github.com/nihitdev/nash-shell'
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'libtomlplusplus.so')
makedepends=('cmake' 'git' 'tomlplusplus')
checkdepends=('python')
optdepends=('starship: alternative prompt engine')
provides=('nash')
conflicts=('nash')
source=('nash-shell::git+https://github.com/nihitdev/nash-shell.git#branch=main')
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/nash-shell"
    local version
    version=$(sed -n 's/^project(nash VERSION \([0-9.]*\) LANGUAGES CXX)$/\1/p' CMakeLists.txt)
    test -n "$version" || return 1
    printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cmake -S "$srcdir/nash-shell" -B "$srcdir/build" \
        -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr -DBUILD_TESTING=ON
    cmake --build "$srcdir/build"
}

check() {
    ctest --test-dir "$srcdir/build" --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install "$srcdir/build"
}
