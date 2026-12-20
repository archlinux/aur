# Maintainer: TheAssFoundation <356856693+TheAssFoundation@users.noreply.github.com>
pkgname=mineral-glass
pkgver=0.4.7
pkgrel=1
pkgdesc='Mineral Glass for Plasma Wayland with MineralCursorGL, Glass Text Clock and Tahoe Launcher'
arch=('x86_64')
url='https://github.com/TheAssFoundation/mineral-glass'
license=('GPL-3.0-only' 'GPL-2.0-or-later' 'AGPL-3.0-or-later' 'MIT' 'ISC')
depends=('kwin>=6.8' 'plasma-workspace' 'libplasma' 'plasma5support' 'libksysguard'
         'breeze' 'hicolor-icon-theme' 'qt6-base' 'qt6-declarative' 'qt6-5compat'
         'kdecoration' 'kcmutils' 'kconfig' 'kcoreaddons' 'kdeclarative' 'ki18n'
         'kiconthemes' 'kirigami' 'kitemmodels' 'knotifications' 'ksvg'
         'kwidgetsaddons' 'kwindowsystem' 'libepoxy' 'libx11' 'libxcb' 'libglvnd'
         'glibc' 'gcc-libs' 'python' 'python-pillow' 'python-pyqt6' 'mesa' 'vulkan-icd-loader')
makedepends=('git' 'cmake' 'extra-cmake-modules' 'ninja' 'qt6-shadertools' 'qt6-tools'
             'vulkan-headers' 'libdrm' 'wayland' 'kconfigwidgets' 'kcrash'
             'kglobalaccel' 'kguiaddons' 'kio' 'kservice')
checkdepends=('appstream')
optdepends=('kdepim-addons: PIM settings for the calendar applet')
conflicts=('mineral-glass-mesh-git')
source=("$pkgname::git+$url.git#tag=v$pkgver?signed")
validpgpkeys=('4432F6A5D9B5FB41D61706F957510BE6600288FE')
sha256sums=('SKIP') # makepkg verifies the signed Git tag against the release key.

build() {
    cmake -S "$pkgname" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DKDE_INSTALL_PLUGINDIR=/usr/lib/qt6/plugins \
        -DKDE_INSTALL_QMLDIR=/usr/lib/qt6/qml \
        -DPython3_EXECUTABLE=/usr/bin/python3 \
        -DMINERALGL_PACKAGE_MANAGED=ON \
        -DMINERALGL_MESH_CURSOR=ON \
        -DMINERAL_KITE_GEM=sapphire \
        -DGLASS_WAYLAND=ON -DGLASS_X11=OFF
    cmake --build build --parallel "${CMAKE_BUILD_PARALLEL_LEVEL:-4}"
}

check() {
    ctest --test-dir build --output-on-failure
    /usr/bin/python3 "$pkgname/packaging/check-mesh.py" "$pkgname" build/cursor/sapphire
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    local data="$pkgdir/usr/share" effects="$pkgdir/usr/lib/qt6/plugins/kwin/effects"
    install -Dm644 "$pkgname/README.md" "$data/doc/$pkgname/README.md"
    test -s "$data/mineral-glass/package-managed"
    test -s "$data/kwin/decorations/org.mineralglass.centered/contents/ui/main.qml"
    test -s "$effects/plugins/liquidglass.so"
    test -s "$effects/configs/kwin_liquidglass_config.so"
    test -s "$pkgdir/usr/lib/qt6/qml/org/mineralgl/libmineralglwidgets.so"
    test -s "$effects/plugins/mineralkite.so"
    test -s "$data/icons/MineralKiteMesh/cursors/left_ptr"
    test -s "$data/mineral-glass/kite/sync.py"
    test -s "$data/systemd/user/mineral-kite.service"
    test -s "$data/plasma/plasmoids/com.jaxparrow07.macoswidgets.clock-glass-text/contents/ui/main.qml"
    test -s "$data/plasma/plasmoids/TahoeLauncher/contents/ui/main.qml"
    test -s "$data/icons/hicolor/256x256/apps/assle.png"
}
