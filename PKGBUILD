# Maintainer: jR4dh3y <https://github.com/jR4dh3y>
pkgname=nonchalant-shell
pkgver=2.0.0
pkgrel=1
pkgdesc="Niri-first Wayland shell with Hyprland support, built with Quickshell"
arch=('any')
url="https://github.com/jR4dh3y/nonchalant-shell"
license=('AGPL-3.0-or-later' 'GPL-3.0-only')
depends=(
    'quickshell>=0.3.2'
    'qt6-declarative' 'qt6-wayland' 'qt6-svg' 'qt6-imageformats' 'qt6-multimedia'
    'syntax-highlighting'
    'bash' 'python' 'python-pillow' 'jq' 'ffmpeg' 'matugen'
    'libpulse' 'wireplumber' 'libnotify' 'glib2' 'wl-clipboard'
    'ttf-phosphor-icons' 'ttf-jetbrains-mono' 'ttf-league-gothic'
)
optdepends=(
    'niri: supported compositor'
    'hyprland: supported compositor'
    'mpvpaper: video wallpapers'
    'networkmanager: Wi-Fi controls'
    'bluez-utils: Bluetooth controls'
    'upower: battery status'
    'power-profiles-daemon: power profile switching'
    'brightnessctl: laptop backlight control'
    'ddcutil: external monitor brightness'
    'yt-dlp: verified YouTube durations for lyrics'
    'libsecret: CLIProxyAPI key storage for Agent Usage'
    'zenity: file pickers in settings'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('00effc80a3f418ea9bceaf13800ffbe9f0bbb079a2740c0e3bc14149da1cd6b2')

package() {
    cd "$pkgname-$pkgver"
    local share="$pkgdir/usr/share/$pkgname"
    install -dm755 "$share"
    cp -a shell.qml cli.sh version config modules assets scripts "$share/"

    # cli.sh resolves the shell from its own directory, so launch it in place.
    install -dm755 "$pkgdir/usr/bin"
    printf '#!/bin/sh\nexec /usr/share/%s/cli.sh "$@"\n' "$pkgname" > "$pkgdir/usr/bin/nonchalant"
    chmod 755 "$pkgdir/usr/bin/nonchalant"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 docs/licenses/impasto.txt "$pkgdir/usr/share/licenses/$pkgname/impasto.txt"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
