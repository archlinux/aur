# Maintainer: TheAssFoundation <356856693+TheAssFoundation@users.noreply.github.com>
pkgname=mineral-glass
pkgver=0.3.0
pkgrel=1
pkgdesc='Mineral and glass KWin effect, settings and applets for KDE Plasma Wayland'
arch=('x86_64')
url='https://github.com/TheAssFoundation/mineral-glass'
license=('GPL-3.0-only' 'GPL-2.0-or-later' 'AGPL-3.0-or-later' 'MIT')
depends=('kwin>=6.6' 'plasma-workspace' 'plasma5support' 'libksysguard'
         'qt6-base' 'qt6-declarative' 'kdecoration' 'kcmutils' 'kconfig'
         'kcoreaddons' 'kdeclarative' 'ki18n' 'kirigami' 'kitemmodels'
         'knotifications' 'kwidgetsaddons' 'libepoxy' 'libx11' 'libxcb')
makedepends=('cmake' 'extra-cmake-modules' 'ninja' 'python'
             'qt6-shadertools' 'qt6-tools')
checkdepends=('appstream')
optdepends=('kdepim-addons: PIM settings for the calendar applet')
source=("$pkgname-$pkgver.tar.gz::https://codeload.github.com/TheAssFoundation/mineral-glass/tar.gz/refs/tags/v$pkgver")
sha256sums=('7c0a44cb648903a9176eea2f2a155eb58eaa98decddeccb3aedea15b2a5600c4')

build() {
    cmake -S "$pkgname-$pkgver" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DMINERALGL_PACKAGE_MANAGED=ON \
        -DGLASS_X11=OFF
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -Dm644 "$pkgname-$pkgver/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
