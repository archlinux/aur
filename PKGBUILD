# Maintainer: ruslan
# SPDX-License-Identifier: GPL-2.0-or-later

pkgname=plasma-keyboard-full-git
pkgver=6.8.80.r570.g1fc5933
pkgrel=1
pkgdesc="KDE Plasma virtual keyboard with full desktop layouts"
arch=('x86_64' 'aarch64')
url="https://github.com/tguruslan/plasma-keyboard-full"
license=('GPL-3.0-only' 'LGPL-2.1-only')
depends=(
    'anthy'
    'kcmutils>=6.28'
    'kconfig>=6.28'
    'kcoreaddons>=6.28'
    'kcrash>=6.28'
    'kemoji>=0.1'
    'kguiaddons>=6.28'
    'ki18n>=6.28'
    'kirigami'
    'kirigami-addons'
    'kitemmodels'
    'kpackage>=6.28'
    'libchewing'
    'libhangul'
    'libpinyin'
    'libplasma>=6.7.3'
    'libxkbcommon'
    'qt6-base>=6.11'
    'qt6-declarative>=6.11'
    'qt6-multimedia>=6.11'
    'qt6-virtualkeyboard'
    'qt6-wayland>=6.11'
    'wayland'
)
makedepends=(
    'cmake'
    'extra-cmake-modules>=6.28'
    'git'
    'ninja'
    'pkgconf'
    'plasma-wayland-protocols'
    'wayland-protocols'
)
provides=('plasma-keyboard')
conflicts=('plasma-keyboard' 'plasma-keyboard-git' 'plasma-keyboard-full')
source=("plasma-keyboard-full::git+${url}.git#branch=master")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/plasma-keyboard-full"
    local version
    version=$(sed -n 's/^set(PROJECT_VERSION "\([^"]*\)").*/\1/p' CMakeLists.txt)
    test -n "$version"
    printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
    cmake -S "$srcdir/plasma-keyboard-full" -B "$srcdir/build" -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_TESTING=ON \
        -DKDE_GIT_COMMIT_HOOKS=OFF \
        -DPLASMA_KEYBOARD_SOUNDS_ENABLED=ON \
        -DPLASMA_KEYBOARD_VIBRATION_ENABLED=ON \
        -DPLASMA_KEYBOARD_LIBPINYIN_ENABLED=ON \
        -DPLASMA_KEYBOARD_LIBCHEWING_ENABLED=ON \
        -DPLASMA_KEYBOARD_LIBHANGUL_ENABLED=ON \
        -DPLASMA_KEYBOARD_ANTHY_ENABLED=ON
    cmake --build "$srcdir/build"
}

check() {
    QT_QPA_PLATFORM=offscreen ctest --test-dir "$srcdir/build" \
        --output-on-failure -R '^(inputenginetest|anthytextcomposertest|pinyintextcomposertest|zhuyintextcomposertest|hangultextcomposertest)$'
}

package() {
    DESTDIR="$pkgdir" cmake --install "$srcdir/build"
}
