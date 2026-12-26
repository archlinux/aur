# Maintainer: Hugo ARNAL <aur at hugoarnal dot com>

pkgname=earport
pkgver=0.8.1
pkgrel=1
pkgdesc="AirPods integration for GNOME Shell on Linux"
url="https://github.com/Anoryth/earport"
license=("GPL-3.0")
arch=("x86_64")
depends=("ffmpeg" "pipewire" "bluez-libs")
makedepends=("meson" "ninja")
provides=("$pkgname")
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v$pkgver.tar.gz")
sha256sums=('e28d491b46cf56af81fed8996cfb18b96e825b714aa3eeb6ac164a8b9a27f51e')

build() {
	cd "$srcdir/$pkgname-$pkgver/daemon"

    meson setup build --buildtype=release --bindir=/usr/bin
    ninja -C build
}

package() {
	cd "$srcdir/$pkgname-$pkgver"

    install -Dm755 daemon/build/earport-daemon "$pkgdir/usr/bin/earport-daemon"
    install -Dm644 daemon/build/earport-daemon.service "$pkgdir/usr/lib/systemd/user/earport-daemon.service"
    install -Dm644 daemon/build/io.github.anoryth.EarPort.service "$pkgdir/usr/share/dbus-1/services/io.github.anoryth.EarPort.service"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
