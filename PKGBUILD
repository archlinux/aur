# Maintainer: Nguyen Phi <nguyenphidt at gmail dot com>
#
# Kept in https://github.com/ngosen/ngosen/tree/main/packaging/aur; its release workflow fills in
# sha256sums and pushes it here. Send changes there.

pkgname=fcitx5-ngosen
# Ngó Sen numbers its own releases from 0.5.0; the epoch keeps them above the 3.5.10 builds.
epoch=1
pkgver=1.15.3
pkgrel=1
_tag=ngosen-$pkgver-$pkgrel
pkgdesc="Ngó Sen, a Vietnamese input method for fcitx5"
arch=('x86_64')
url="https://github.com/ngosen/ngosen"
license=('GPL-3.0-or-later' 'CC-BY-SA-4.0' 'ODC-By-1.0')
depends=('fcitx5' 'fcitx5-gtk' 'fcitx5-qt' 'hicolor-icon-theme'
         'glibc' 'libstdc++' 'libgcc' 'libxcb' 'python-dbus')
optdepends=('python-qtpy: settings window in Qt'
            'python-pyqt6: settings window in Qt'
            'qt6-svg: settings window in Qt'
            'python-gobject: settings window in GTK, opened on GNOME, Cinnamon and Xfce'
            'libadwaita: settings window in GTK, opened on GNOME, Cinnamon and Xfce'
            'fcitx5-configtool: adding Ngó Sen to the fcitx5 input methods')
makedepends=('cmake' 'extra-cmake-modules' 'rust' 'librsvg')
options=('!debug')
install=fcitx5-ngosen.install
source=("$_tag.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('5d3593de83fe72f77792c994f10bf9c6a0ca00a2718887b5cbb83a2fcfbf55fb')

build() {
    cmake -S "ngosen-$_tag" -B build \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBDIR=/usr/lib \
        -DBUILD_TESTING=ON
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure -j"$(nproc)"
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
