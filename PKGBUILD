# Maintainer: ruslan
# SPDX-License-Identifier: BSD-2-Clause

pkgname=kemoji-git
pkgver=0.2.r125.g0b6fd03
pkgrel=1
pkgdesc="KDE emoji data and QML components"
arch=('x86_64' 'aarch64')
url="https://invent.kde.org/libraries/kemoji"
license=('LGPL-2.0-or-later' 'LGPL-3.0-only' 'Unicode-3.0')
depends=('ki18n>=6.17' 'kirigami>=6.17' 'qt6-base>=6.10' 'qt6-declarative>=6.10')
makedepends=('cmake' 'extra-cmake-modules>=6.17' 'git' 'ninja')
provides=("kemoji=$pkgver")
conflicts=('kemoji')
source=("kemoji::git+${url}.git#branch=master")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/kemoji"
    local version
    version=$(sed -n 's/^project(KEmoji VERSION \([^ )]*\)).*/\1/p' CMakeLists.txt)
    test -n "$version"
    printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
    cmake -S "$srcdir/kemoji" -B "$srcdir/build" -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_TESTING=OFF
    cmake --build "$srcdir/build"
}

package() {
    DESTDIR="$pkgdir" cmake --install "$srcdir/build"
    install -Dm644 "$srcdir/kemoji/LICENSES/Unicode-3.0.txt" "$pkgdir/usr/share/licenses/$pkgname/Unicode-3.0.txt"
}
