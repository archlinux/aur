# SPDX-FileCopyrightText: 2026 SnapeTech contributors
# SPDX-License-Identifier: CC0-1.0
pkgname=kwing-git
pkgver=0.3.80.r340.g7512282
pkgrel=1
pkgdesc='Kwi terminal fork with horizontal sidebar tabs and the Chocula theme'
arch=('x86_64')
url='https://github.com/snapetech-org/kwiNG'
license=('GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL')
depends=('kconfig' 'kcoreaddons' 'kcolorscheme' 'kdbusaddons' 'kguiaddons' 'ki18n'
         'kio' 'kirigami' 'kirigami-addons' 'kirigami-app-components'
         'kitemmodels' 'knotifications' 'kpty' 'kwindowsystem' 'libghostty-vt>=1.1.0'
         'libx11' 'ncurses' 'qqc2-desktop-style' 'qt6-base' 'qt6-declarative')
makedepends=('cmake' 'extra-cmake-modules' 'git' 'ninja' 'python')
provides=('kwing')
conflicts=('kwing' 'kwi' 'kwi-git')
source=('kwing::git+https://github.com/snapetech-org/kwiNG.git#branch=main')
sha256sums=('SKIP')

pkgver() {
    cd kwing
    local version
    version=$(sed -nE 's/^project\(kwi VERSION ([0-9.]+) .*/\1/p' CMakeLists.txt)
    test -n "$version"
    printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cmake -S kwing -B build -G Ninja -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_BUILD_TYPE=Release -DBUILD_KPART=OFF -DBUILD_TESTING=OFF
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 kwing/LICENSES/LicenseRef-KDE-Accepted-GPL.txt \
        "$pkgdir/usr/share/licenses/$pkgname/LicenseRef-KDE-Accepted-GPL.txt"
}
