# Maintainer: Bill Sideris <bill88t@feline.gr>
pkgbase=nirikat
pkgname=nirikat-git
pkgver=r19.g03e0439
pkgrel=1
pkgdesc='Android KitKat-inspired status bar, notifications and app launcher for Niri'
arch=('any')
url='https://github.com/bill88t/nirikat'
license=('unknown')
depends=(
    'python>=3.11'
    'gtk4>=4.16'
    'python-gobject>=3.48.2'
    'python-setproctitle'
    'gtk4-layer-shell'
    'graphene'
    'wayland'
    'libxkbcommon'
    'libdbusmenu-glib'
)
makedepends=('git')
optdepends=(
    'brightnessctl: brightness slider'
    'wireplumber: PipeWire volume slider'
    'networkmanager: Wi-Fi and Airplane mode tiles'
    'nm-connection-editor: Wi-Fi tile tap action'
    'bluez-utils: Bluetooth tile power control'
    'blueman: Bluetooth tile tap action'
)
backup=('etc/kitkat-statusbar/config.toml')
provides=("nirikat=$pkgver" "kitkat-statusbar=$pkgver")
conflicts=('nirikat' 'kitkat-statusbar')
replaces=('kitkat-statusbar')
source=("nirikat::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/nirikat"
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
    cd "$srcdir/nirikat"
    local module_file
    local module_dir="$pkgdir/usr/lib/nirikat/kitkat_statusbar"
    for module_file in kitkat_statusbar/*.py; do
        install -Dm644 "$module_file" "$module_dir/${module_file##*/}"
    done
    install -Dm644 kitkat_statusbar/assets/ic_notify_clear_normal.png \
        "$module_dir/assets/ic_notify_clear_normal.png"
    install -Dm644 config.toml "$pkgdir/etc/kitkat-statusbar/config.toml"
    install -Dm755 packaging/nirikat-bar "$pkgdir/usr/bin/nirikat-bar"
    install -Dm755 packaging/nirikat-launcher "$pkgdir/usr/bin/nirikat-launcher"
    install -Dm755 packaging/nirikat-keyboard "$pkgdir/usr/bin/nirikat-keyboard"
    ln -s nirikat-bar "$pkgdir/usr/bin/kitkat-statusbar"
}
