# Maintainer: guiodic <guido.iodice@gmail.com>

pkgname=appmenu-gtk-module-wayland
pkgver=26.12.26
pkgrel=1
pkgdesc='GTK3 and GTK4 global menu integration for KDE Plasma on Wayland'
arch=(x86_64 aarch64)
url="https://github.com/guiodic/$pkgname"
license=('LGPL-3.0-or-later')
depends=(dbus glib2 glibc gtk3 libdbusmenu-glib libdbusmenu-gtk3 libx11 wayland)
makedepends=(cmake gtk4 systemd)
optdepends=('gtk4: global menu support for GTK4 applications')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('c00d5f54fa416aef15b084ec9a3e02cfbcf54a4b0f29d7cac6ccf14462c35fb9')

build() {
    cmake -S "$pkgname-$pkgver" -B build \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DBUILD_GTK3=ON \
        -DBUILD_GTK4=ON
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
