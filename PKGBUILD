# Maintainer: Nguyen Phi <nguyenphidt at gmail dot com>
#
# Kept in https://github.com/ngosen/ngosen/tree/main/packaging/aur; its release workflow
# pushes it here. Send changes there.

pkgname=fcitx5-ngosen-git
# Ngó Sen numbers its own releases from 0.5.0; the epoch keeps them above the 3.5.10 builds.
epoch=1
pkgver=1.21.0.1.r5.gadb8d5cf
pkgrel=1
pkgdesc="Ngó Sen, a Vietnamese input method for fcitx5 (development version)"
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
makedepends=('git' 'cmake' 'ninja' 'extra-cmake-modules' 'rust' 'librsvg')
provides=("fcitx5-ngosen=$epoch:$pkgver")
conflicts=('fcitx5-ngosen')
options=('!debug')
install=fcitx5-ngosen.install
# next is where features are tried before a release.
source=("git+$url.git#branch=next")
sha256sums=('SKIP')

pkgver() {
    git -C ngosen describe --long --tags --match 'ngosen-*' |
        sed 's/^ngosen-//; s/-\([0-9]*\)-g/.r\1.g/; s/-/./'
}

build() {
    # makepkg keeps the folder of an earlier version, which may use another generator.
    rm -rf build
    cmake -S ngosen -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INSTALL_LIBDIR=/usr/lib \
        -DBUILD_TESTING=OFF
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    mv "$pkgdir/usr/share/licenses/fcitx5-ngosen" "$pkgdir/usr/share/licenses/$pkgname"
}
