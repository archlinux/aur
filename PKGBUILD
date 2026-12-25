# Maintainer: John Oberhauser <j.aur@obez.io>
pkgname=okshell
pkgver=0.24.0
pkgrel=1
pkgdesc="A customizable shell for Wayland"
license=('GPL-3.0-only')
arch=('x86_64')
url="https://github.com/JohnOberhauser/OkShell"
depends=(
    'accountsservice'
    'alsa-lib'
    'bluez'
    'gtk4'
    'gtk4-layer-shell'
    'fftw'
    'libnotify'
    'libpipewire'
    'libpulse'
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
    'matugen: wallpaper color scheme and theming other apps'
    'niri: supported compositor'
    'xdg-utils: open saved screenshots and recordings'
)
makedepends=(
    'clang'
    'rust'
)
options=(!lto)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('18da4105603924d2a2f2822433b3eef3a8b145bdebabd7930c289cd514b2eeab')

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
