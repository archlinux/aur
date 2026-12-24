# Maintainer: John Oberhauser <j.aur@obez.io>
pkgname=okshell
pkgver=0.23.0
pkgrel=1
pkgdesc="A customizable shell for Wayland"
license=('GPL-3.0-only')
arch=('x86_64')
url="https://github.com/JohnOberhauser/OkShell"
depends=(
    'accountsservice'
    'bluez'
    'gtk4'
    'gtk4-layer-shell'
    'hyprpicker'
    'libnotify'
    'libpipewire'
    'libpulse'
    'matugen'
    'networkmanager'
    'pam'
    'pipewire-alsa'
    'power-profiles-daemon'
    'udisks2'
    'upower'
    'wf-recorder'
    'wl-clipboard'
)
optdepends=(
    'hyprland: supported compositor'
    'niri: supported compositor'
)
makedepends=(
    'clang'
    'rust'
)
options=(!lto)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('f9bf960bb91b3684983aaf23ac641e2c16a2d7dc700923205fd9cf3f7e68e496')

build() {
    cd "OkShell-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo build --release --workspace
}

package() {
    cd "OkShell-$pkgver"

    install -Dm755 target/release/okshell     "$pkgdir/usr/bin/okshell"
    install -Dm755 target/release/okshellctl  "$pkgdir/usr/bin/okshellctl"
    install -Dm755 target/release/okshellshare "$pkgdir/usr/bin/okshellshare"

    install -dm755 "$pkgdir/usr/share/icons"
    cp -r icons/OkMaterial  "$pkgdir/usr/share/icons/"
    cp -r icons/OkPhosphor  "$pkgdir/usr/share/icons/"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
