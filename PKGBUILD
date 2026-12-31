# Maintainer: Marley <warburtonmarley@proton.me>
pkgname=arch-gtk
pkgver=1.0.7
pkgrel=1
pkgdesc="A clean GTK4/Libadwaita system settings and telemetry app for Arch Linux"
arch=('any')
url="https://github.com/marleylinux/arch-gtk"
license=('GPL-3.0-only')
depends=('python>=3.11' 'python-gobject' 'gtk4>=4.16' 'libadwaita>=1.6' 'libpulse')
optdepends=(
  'networkmanager: Internet tab (Ethernet, WiFi, DNS, VPN)'
  'bluez: Bluetooth tab'
  'polkit: Privileged actions via pkexec (firewall, services, hostname/shell, SSD TRIM, pacman maintenance, Tailscale)'
  'wlr-randr: Displays tab on wlroots WMs like River/labwc/Wayfire (not needed on Hyprland/Sway/Niri)'
  'xorg-xrandr: Displays tab on X11 sessions (only needed on X11)'
  'xorg-xinput: Mouse & touchpad settings on X11 sessions (only needed on X11)'
  'xorg-xset: Keyboard repeat rate on X11 sessions (only needed on X11)'
  'xorg-setxkbmap: Keyboard layout on X11 sessions (only needed on X11)'
  'swaybg: Wallpaper tab on Wayland WMs (only one needed: swaybg, hyprpaper, awww, swww, or feh; Sway output bg also uses swaybg)'
  'power-profiles-daemon: Power profiles on the Power tab (only one needed: power-profiles-daemon or tuned)'
  'udisks2: Safe USB drive mount and eject on the Storage tab'
  'ufw: Firewall tab (only one needed: ufw or firewalld)'
  'pacman-contrib: Safe update checks (checkupdates) and cache cleaning (paccache) on the Arch Updates tab'
  'reflector: Optional mirrorlist refresh button on the Arch Updates tab'
  'hyprsunset: Night Light color temperature on Hyprland (or wlsunset/gammastep on other WMs)'
  'nvidia-utils: NVIDIA GPU load, temperature, VRAM, and power telemetry via nvidia-smi'
  'python-cairo: Solo system tray status badges'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/marleylinux/arch-gtk/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('bae1c80f52ba0277c1179a0d22c037c263f3453d5df882560a11d93f6b675614')

package() {
  cd "$srcdir/$pkgname-$pkgver"

  # copy python files to the system share folder
  install -d "$pkgdir/usr/share/arch-gtk"
  install -m644 src/*.py "$pkgdir/usr/share/arch-gtk/"
  chmod 755 "$pkgdir/usr/share/arch-gtk/app.py"
  python -m compileall -q -f -d /usr/share/arch-gtk "$pkgdir/usr/share/arch-gtk"

  # copy graphics and logos into assets
  install -d "$pkgdir/usr/share/arch-gtk/assets"
  cp -R src/assets/. "$pkgdir/usr/share/arch-gtk/assets/"
  find "$pkgdir/usr/share/arch-gtk/assets" -type d -exec chmod 755 {} +
  find "$pkgdir/usr/share/arch-gtk/assets" -type f -exec chmod 644 {} +

  # install hicolor launcher icons
  for size in 16 24 32 48 64 128 256 512; do
    install -d "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
    install -m644 "src/assets/icons/${size}x${size}/com.marley.arch-gtk.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/com.marley.arch-gtk.png"
  done

  # install desktop launcher
  install -Dm644 "com.marley.arch-gtk.desktop" "$pkgdir/usr/share/applications/com.marley.arch-gtk.desktop"

  # create executable wrapper in /usr/bin
  install -d "$pkgdir/usr/bin"
  cat <<WRAPPER > "$pkgdir/usr/bin/arch-gtk"
#!/bin/sh
export PYTHONPATH="/usr/share/arch-gtk\${PYTHONPATH:+:\$PYTHONPATH}"
exec /usr/bin/python3 /usr/share/arch-gtk/app.py "\$@"
WRAPPER
  chmod 755 "$pkgdir/usr/bin/arch-gtk"
}
