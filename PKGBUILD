# Maintainer: Aaron Bockelie <aaronsb@gmail.com>
pkgname=bosectl-qt
pkgver=0.8.0
pkgrel=1
pkgdesc="Qt6 system tray app for controlling Bose headphones via the BMAP protocol"
arch=('x86_64' 'aarch64')
url="https://github.com/aaronsb/bosectl-qt"
license=('MIT')
depends=(
    'qt6-base'
    'qt6-svg'  # QIcon loads the tray SVGs through the Qt SVG plugin.
    'bluez-libs'
    'bluez'
    # CMake installs bosectl-qt.svg into
    # /usr/share/icons/hicolor/scalable/apps, and that hierarchy is owned by
    # hicolor-icon-theme. Nothing in this file mentions the icon, which is why
    # the dependency was missed: the install comes from the build system, not
    # from package().
    'hicolor-icon-theme'
)
makedepends=(
    'cmake'
    'git'
    'gcc'
)
# The bosectl submodule commit that this release is pinned to.
# Bump along with the main pkgver when updating.
_bosectl_commit=67386bff61e3810c4af703215a4c2761bc62aaf0
source=(
    "$pkgname-$pkgver.tar.gz::https://github.com/aaronsb/bosectl-qt/archive/v$pkgver.tar.gz"
    "bosectl::git+https://github.com/aaronsb/bosectl.git#commit=$_bosectl_commit"
)
sha256sums=(
    '4bbe00152587aea0c28fa5a2ce968169f7d6d1749f1cc30c962e5383d06c7ccb'
    'SKIP'
)

prepare() {
    cd "$pkgname-$pkgver"
    # Wire up the submodule from the separate git source
    rmdir lib/bosectl 2>/dev/null || rm -rf lib/bosectl
    cp -r "$srcdir/bosectl" lib/bosectl
}

build() {
    cd "$pkgname-$pkgver"
    cmake -B build \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -Wno-dev
    cmake --build build
}

package() {
    cd "$pkgname-$pkgver"
    DESTDIR="$pkgdir" cmake --install build

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
