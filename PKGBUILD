# Maintainer: Pierre Bertet <hi@bpier.re>
pkgname=flameshot-fast
pkgver=15.0.0.fast.2
pkgrel=1
pkgdesc='Flameshot with faster single-monitor Wayland screenshots via wlr-screencopy and wl-copy'
arch=('x86_64')
url='https://github.com/bpierre/flameshot-fast'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'qt6-base' 'qt6-svg' 'kguiaddons'
         'hicolor-icon-theme' 'wayland' 'wl-clipboard')
makedepends=('cmake' 'ninja' 'qt6-tools')
checkdepends=('desktop-file-utils')
optdepends=('xdg-desktop-portal: fallback screenshot capture with a desktop-specific backend'
            'qt6-imageformats: additional export formats'
            'gnome-shell-extension-appindicator: tray icon on GNOME')
provides=("flameshot=${pkgver%.fast.*}")
conflicts=('flameshot')
options=('!debug')

_tag=v${pkgver/.fast./-fast.}
_colors=5d52e907e50dc88cf969b41cea44665ff6c475b1
_project="$pkgname-$pkgver"
source=(
    "Qt-Color-Widgets-$_colors.tar.gz::https://gitlab.com/mattbas/Qt-Color-Widgets/-/archive/$_colors/Qt-Color-Widgets-$_colors.tar.gz"
    "$url/releases/download/$_tag/$_project.tar.gz"
)
sha256sums=(
    '99edd39dca0367b1cfd388bf031c4915137580bd73f87c65f7720b8a4af14efa'
    'd6ffca60f69b2147076c04c49c77aeb6594f0ba9c09bff33e77a1df6702aff21'
)

build() {
    export GIT_HASH=a2d66bc
    cmake -S "$_project" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr \
        -DFETCHCONTENT_SOURCE_DIR_QTCOLORWIDGETS="$srcdir/Qt-Color-Widgets-$_colors" \
        -DFETCHCONTENT_FULLY_DISCONNECTED=ON -DUSE_KDSINGLEAPPLICATION=OFF \
        -DDISABLE_UPDATE_CHECKER=ON -DUSE_WAYLAND_CLIPBOARD=ON \
        -DUSE_WAYLAND_FAST_CAPTURE=ON -DFLAMESHOT_BUILD_TESTS=ON
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
    desktop-file-validate build/src/share/applications/org.flameshot.Flameshot.desktop
}

package() {
    # Install Flameshot only, excluding the bundled Qt Designer plugin.
    DESTDIR="$pkgdir" cmake --install build/src
}
