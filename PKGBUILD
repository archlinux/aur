# Maintainer: Nguyen Phi <nguyenphidt at gmail dot com>
#
# Kept in https://github.com/ngosen/ngosen/tree/main/packaging/aur; its release workflow fills in
# sha256sums and pushes it here. Send changes there.

pkgname=fcitx5-ngosen
# Ngó Sen numbers its own releases from 0.5.0; the epoch keeps them above the 3.5.10 builds.
epoch=1
pkgver=1.20.2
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
makedepends=('cmake' 'ninja' 'extra-cmake-modules' 'rust' 'librsvg')
options=('!debug')
install=fcitx5-ngosen.install
source=("$_tag.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('65e11cab5ec4c3e7b90fbb42e8bb2feb164c63f606819a317b444346b452cc4a')

build() {
    # makepkg keeps the folder of an earlier version, which may use another generator.
    rm -rf build
    # CI ran the tests on Arch before the release.
    cmake -S "ngosen-$_tag" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBDIR=/usr/lib \
        -DBUILD_TESTING=OFF
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
