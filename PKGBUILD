# Maintainer: Your Name <your.email@example.com>
pkgname=kdedimmer
pkgver=1.2.0
pkgrel=1
pkgdesc="Click-through screen dimmer overlay for KDE Plasma Wayland"
arch=('x86_64')
url="https://github.com/Ekats/kdedimmer"
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-wayland' 'layer-shell-qt' 'wayland' 'plasma-workspace')
makedepends=('cmake')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('c9739ea1c6cb74f73a856e50d588064b5d6196017732357aa051b6751f227d98')

build() {
    cd "$pkgname-$pkgver"
    cmake -B build \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 build/kdedimmer "$pkgdir/usr/bin/kdedimmer"
    install -Dm644 kdedimmer.service "$pkgdir/usr/lib/systemd/user/kdedimmer.service"
    install -Dm644 plasmoid/metadata.json "$pkgdir/usr/share/plasma/plasmoids/org.kde.kdedimmer/metadata.json"
    install -Dm644 plasmoid/contents/ui/main.qml "$pkgdir/usr/share/plasma/plasmoids/org.kde.kdedimmer/contents/ui/main.qml"
}
