# Maintainer: giosuel <me@giosuel.ch>
pkgname=lituus-bin
_pkgname=lituus
pkgver=0.5.1
pkgrel=1
pkgdesc='Settings app for Hyprland and other desktops without one (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/giosuel/lituus'
license=('AGPL-3.0-or-later' 'OFL-1.1')
# The libraries for X11, Wayland and OpenGL are loaded at runtime (winit, glutin).
depends=('fontconfig' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libx11' 'libxcursor' 'libxi'
         'libxkbcommon' 'libxkbcommon-x11' 'libxrandr' 'networkmanager' 'wayland')
optdepends=('networkmanager-openvpn: OpenVPN connections'
            'networkmanager-openconnect: Cisco AnyConnect connections, with web sign-in'
            'bluez: Bluetooth, and files over Bluetooth (its obexd)'
            'pipewire-pulse: the Sound page and Bluetooth audio profiles'
            'hyprland: Displays, Keyboard, Mouse & touchpad and Shortcuts, and parts of Power, Night light and Accessibility'
            'upower: the batteries on Power'
            'power-profiles-daemon: the power profile on Power'
            'hypridle: the idle times on Power'
            'brightnessctl: dimming the screens before they turn off'
            'hyprlock: locking the screen when idle (or swaylock, gtklock)'
            'cups: the Printers page'
            'avahi: printers found on the network'
            'cups-pk-helper: changing printers as a user who is not a CUPS admin'
            'gsettings-desktop-schemas: Appearance and Accessibility (with dconf)'
            'dconf: keeping what Appearance and Accessibility change'
            'awww: the Wallpaper page (or hyprpaper)'
            'hyprpaper: the Wallpaper page (or awww)'
            'hyprsunset: the Night light page'
            'matugen: colours that follow the wallpaper'
            'xdg-terminal-exec: the default terminal on Default apps'
            'pacman-contrib: current update counts on System (checkupdates)'
            'orca: the screen reader on Accessibility'
            'hyprpolkitagent: admin passwords for renaming the computer, Date & language and shared connections (or another polkit agent)'
            'xdg-desktop-portal: file dialogs (certificates, VPN files, files to send)'
            'gnome-keyring: passwords kept "for me only" (or KWallet)')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!debug') # the release binary is already stripped
source_x86_64=("$url/releases/download/v$pkgver/Lituus-$pkgver-linux-x64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/Lituus-$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=('1a92fe80bff6d6327570648cad929c831981be355de6e92a32e62e96cedab3af')
sha256sums_aarch64=('d7b79f44c59e4960c1db9da4df690245ccd801c60ef11c2f567cd0898ada1da2')

package() {
  case "$CARCH" in
    x86_64) cd "Lituus-$pkgver-linux-x64" ;;
    aarch64) cd "Lituus-$pkgver-linux-arm64" ;;
  esac
  install -Dm755 lituus -t "$pkgdir/usr/bin"
  install -Dm644 packaging/linux/ch.giosuel.Lituus.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 packaging/linux/ch.giosuel.Lituus.metainfo.xml -t "$pkgdir/usr/share/metainfo"
  install -Dm644 packaging/linux/icons/ch.giosuel.Lituus.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$_pkgname"
  # The fonts built into the binary.
  install -Dm644 crates/app/ui/fonts/*-LICENSE.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
