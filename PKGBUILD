# Maintainer: Marley <warburtonmarley@proton.me>
pkgname=bar-gtk
pkgver=1.0.1
pkgrel=1
pkgdesc="A clean GTK4/Libadwaita Wayland status bar and visual studio"
arch=('any')
url="https://github.com/marleylinux/bar-gtk"
license=('GPL-3.0-only')
depends=('python>=3.11' 'python-gobject' 'python-cairo' 'gtk4>=4.16' 'libadwaita>=1.6' 'gtk4-layer-shell')
optdepends=(
  'libpulse: Sound & Volume and Mic controls via pactl (or wireplumber)'
  'wireplumber: Sound & Volume and Mic controls via wpctl (or libpulse)'
  'networkmanager: Network module and WiFi switcher via nmcli (or iwd)'
  'iwd: Network module via iwctl (or networkmanager)'
  'bluez-utils: Bluetooth module and paired device controls via bluetoothctl'
  'playerctl: Media Player module and Now Playing wallpaper widget'
  'brightnessctl: Brightness module scroll and slider controls (or light)'
  'swaync: Notifications & DND module (or mako, dunst, fnott)'
  'power-profiles-daemon: Power Profiles in Quick Settings'
  'hyprsunset: Night Light toggle in Quick Settings on Hyprland (or wlsunset, gammastep)'
  'nvidia-utils: NVIDIA GPU usage, clock speed, and temperature telemetry via nvidia-smi'
  'wlr-randr: Monitor detection on wlroots compositors (River, Labwc, Wayfire, MangoWC, dwl)'
  'lswt: Active Window and Window Taskbar on wlroots compositors'
  'wlrctl: Clickable Window Taskbar actions on wlroots compositors'
  'launcher-gtk: Native GTK4 Wayland application drawer for the App Launcher module'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/marleylinux/bar-gtk/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d90c2fa2ed1d47af15495e08665a40187009d4ea63d6debba2946ad322effd8c')

package() {
  cd "$srcdir/$pkgname-$pkgver"

  # copy python files to the system share folder
  install -d "$pkgdir/usr/share/bar-gtk"
  install -m644 src/*.py "$pkgdir/usr/share/bar-gtk/"
  chmod 755 "$pkgdir/usr/share/bar-gtk/app.py"
  python -m compileall -q -f -d /usr/share/bar-gtk "$pkgdir/usr/share/bar-gtk"

  # copy graphics and logos into assets
  install -d "$pkgdir/usr/share/bar-gtk/assets"
  cp -R src/assets/. "$pkgdir/usr/share/bar-gtk/assets/"
  find "$pkgdir/usr/share/bar-gtk/assets" -type d -exec chmod 755 {} +
  find "$pkgdir/usr/share/bar-gtk/assets" -type f -exec chmod 644 {} +

  # install hicolor launcher icons
  for size in 16 24 32 48 64 128 256 512; do
    install -d "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
    install -m644 "src/assets/icons/${size}x${size}/com.marley.bar-gtk.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/com.marley.bar-gtk.png"
  done

  # install desktop launcher
  install -Dm644 "com.marley.bar-gtk.desktop" "$pkgdir/usr/share/applications/com.marley.bar-gtk.desktop"

  # create executable wrapper in /usr/bin
  install -d "$pkgdir/usr/bin"
  cat <<WRAPPER > "$pkgdir/usr/bin/bar-gtk"
#!/bin/sh
export PYTHONPATH="/usr/share/bar-gtk\${PYTHONPATH:+:\$PYTHONPATH}"
exec /usr/bin/python3 /usr/share/bar-gtk/app.py "\$@"
WRAPPER
  chmod 755 "$pkgdir/usr/bin/bar-gtk"
}
