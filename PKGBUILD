# Maintainer: Anderson_Araujo <https://github.com/araujo791>
pkgname=machctrl-bin
pkgver=3.0.3
pkgrel=1
pkgdesc='Linux hardware monitor with fan curves, temperature monitoring and power profiles (prebuilt)'
arch=(x86_64)
url='https://github.com/araujo791/MachCtrl-GTK4'
license=(MIT)
depends=(glibc gcc-libs gtk3 webkit2gtk-4.1 glib2 cairo gdk-pixbuf2 libsoup3 librsvg lm_sensors dmidecode sudo systemd polkit util-linux pacman-contrib which)
optdepends=('kio: KDE trash support' 'gvfs: GIO trash support' 'nvidia-utils: NVIDIA monitoring' 'cpupower: CPU frequency control')
provides=("machctrl=$pkgver")
conflicts=(machctrl machctrl-git)
options=(!strip !debug)
source=("$url/releases/download/v$pkgver/machctrl-$pkgver-x86_64.tar.gz")
sha256sums=('3109e96982edf99fb169b3e950897ed51edb19bba22d3a2541645265b90d4c96')

package() {
    cd "$srcdir/machctrl-$pkgver-x86_64"
    install -Dm755 machctrl "$pkgdir/usr/lib/machctrl/machctrl"
    install -Dm755 machctrl-launcher "$pkgdir/usr/bin/machctrl"
    install -Dm755 start-admin "$pkgdir/usr/lib/machctrl/start-admin"
    install -Dm755 machctrld "$pkgdir/opt/machctrl/machctrld"
    install -Dm644 machctrld.service "$pkgdir/usr/lib/systemd/system/machctrld.service"
    install -Dm644 machctrl.desktop "$pkgdir/usr/share/applications/machctrl.desktop"
    install -Dm644 app-icon.png "$pkgdir/usr/share/pixmaps/machctrl.png"
}
