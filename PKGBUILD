# Maintainer: Anderson_Araujo <https://github.com/araujo791>
pkgname=machctrl-bin
pkgver=3.0.6
pkgrel=1
install=machctrl.install
pkgdesc='Linux hardware monitor with fan curves, temperature monitoring and power profiles (prebuilt)'
arch=(x86_64)
url='https://github.com/araujo791/MachCtrl-GTK4'
license=(MIT)
depends=(glibc gcc-libs gtk3 webkit2gtk-4.1 glib2 cairo gdk-pixbuf2 libsoup3 librsvg systemd util-linux)
optdepends=('pacman-contrib: limpeza de cache com paccache' 'dmidecode: leitura alternativa de memoria' 'kio: KDE trash support' 'gvfs: GIO trash support' 'nvidia-utils: NVIDIA monitoring' 'cpupower: CPU frequency control')
provides=("machctrl=$pkgver")
conflicts=(machctrl machctrl-git)
options=(!strip !debug)
source=("https://raw.githubusercontent.com/araujo791/MachCtrl-GTK4/c32711aae365fffc6fd0afd23b5f0049f9bab3fd/dist-aur/machctrl-$pkgver-x86_64.tar.gz")
sha256sums=('c20b1efb4dcbb6e9ec79367f6476d32b3154a698a8754edfdc7fec2715b3b24a')

package() {
    cd "$srcdir/machctrl-$pkgver-x86_64"
    install -Dm755 machctrl "$pkgdir/usr/lib/machctrl/machctrl"
    install -Dm755 machctrl-launcher "$pkgdir/usr/bin/machctrl"
    install -Dm755 machctrld "$pkgdir/opt/machctrl/machctrld"
    install -Dm644 machctrld.service "$pkgdir/usr/lib/systemd/system/machctrld.service"
    install -Dm644 machctrl.desktop "$pkgdir/usr/share/applications/machctrl.desktop"
    install -Dm644 app-icon.png "$pkgdir/usr/share/pixmaps/machctrl.png"
}
