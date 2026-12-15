# Maintainer: Marley <warburtonmarley@proton.me>
pkgname=ryzenadj-gtk
pkgver=1.9.0
pkgrel=1

pkgdesc="A modern, polished GTK4/Libadwaita graphical wrapper for ryzenadj (AMD power management adjustment tool)."
arch=('any')
url="https://github.com/marleylinux/Ryzenadj-gtk"
license=('GPL-3.0-only')
install=ryzenadj-gtk.install
depends=('python>=3.11' 'python-gobject' 'gtk4>=4.16' 'libadwaita>=1.6' 'ryzenadj')
optdepends=('ryzen_smu-dkms-git: enhanced hardware monitoring and control')
source=("$pkgname-$pkgver-$pkgrel.tar.gz::https://github.com/marleylinux/Ryzenadj-gtk/archive/refs/tags/v${pkgver}-${pkgrel}.tar.gz")
sha256sums=('072e51ef3d161cbdf2a754b8f0f6b68c8fb004c412609cea1990ebe571af56b0')


package() {
  cd "$srcdir/Ryzenadj-gtk-$pkgver-$pkgrel"

  # copy our python code files and timer helper to the system share folder
  install -d "$pkgdir/usr/share/ryzenadj-gtk"
  install -m644 src/*.py "$pkgdir/usr/share/ryzenadj-gtk/"
  chmod 755 "$pkgdir/usr/share/ryzenadj-gtk/app.py"
  install -m755 src/ryzenadj-gtk-timer.sh "$pkgdir/usr/share/ryzenadj-gtk/ryzenadj-gtk-timer.sh"

  # put our graphics and logos in the asset folder
  install -d "$pkgdir/usr/share/ryzenadj-gtk/assets"
  cp -r src/assets/. "$pkgdir/usr/share/ryzenadj-gtk/assets/"
  find "$pkgdir/usr/share/ryzenadj-gtk/assets" -type d -exec chmod 755 {} +
  find "$pkgdir/usr/share/ryzenadj-gtk/assets" -type f -exec chmod 644 {} +

  # set up the system launcher icons
  for size in 16 24 32 48 64 128 256 512; do
    install -d "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
    install -m644 "src/assets/icons/${size}x${size}/com.marley.ryzenadj-gtk.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/com.marley.ryzenadj-gtk.png"
  done

  # install the menu desktop launcher
  install -Dm644 "com.marley.ryzenadj-gtk.desktop" "$pkgdir/usr/share/applications/com.marley.ryzenadj-gtk.desktop"

  # copy systemd services, persistence timer, and sleep hook
  install -Dm644 "ryzenadj-gtk-apply.service" "$pkgdir/usr/lib/systemd/system/ryzenadj-gtk-apply.service"
  install -Dm644 "ryzenadj-gtk-persist.service" "$pkgdir/usr/lib/systemd/system/ryzenadj-gtk-persist.service"
  install -Dm644 "ryzenadj-gtk-persist.timer" "$pkgdir/usr/lib/systemd/system/ryzenadj-gtk-persist.timer"
  install -Dm755 "ryzenadj-gtk-sleep" "$pkgdir/usr/lib/systemd/system-sleep/ryzenadj-gtk"

  # add passwordless sudo rules for wheel group users so ryzenadj can apply limits on demand
  # (group-based for AUR/packages; install.sh uses per-$SUDO_USER rules for manual installs)
  install -d -m750 "$pkgdir/etc/sudoers.d"
  cat <<WRAPPER > "$pkgdir/etc/sudoers.d/ryzenadj-gtk"
%wheel ALL=(ALL) NOPASSWD: /usr/bin/ryzenadj
%wheel ALL=(ALL) NOPASSWD: /usr/local/bin/ryzenadj
%wheel ALL=(ALL) NOPASSWD: /usr/bin/systemctl enable ryzenadj-gtk-apply.service
%wheel ALL=(ALL) NOPASSWD: /usr/bin/systemctl disable ryzenadj-gtk-apply.service
%wheel ALL=(ALL) NOPASSWD: /usr/bin/systemctl enable --now ryzenadj-gtk-apply.service
%wheel ALL=(ALL) NOPASSWD: /usr/bin/systemctl disable --now ryzenadj-gtk-apply.service
%wheel ALL=(ALL) NOPASSWD: /usr/bin/systemctl is-enabled ryzenadj-gtk-apply.service
%wheel ALL=(ALL) NOPASSWD: /usr/bin/systemctl enable ryzenadj-gtk-persist.timer
%wheel ALL=(ALL) NOPASSWD: /usr/bin/systemctl disable ryzenadj-gtk-persist.timer
%wheel ALL=(ALL) NOPASSWD: /usr/bin/systemctl enable --now ryzenadj-gtk-persist.timer
%wheel ALL=(ALL) NOPASSWD: /usr/bin/systemctl disable --now ryzenadj-gtk-persist.timer
%wheel ALL=(ALL) NOPASSWD: /usr/bin/systemctl is-enabled ryzenadj-gtk-persist.timer
%wheel ALL=(ALL) NOPASSWD: /usr/share/ryzenadj-gtk/ryzenadj-gtk-timer.sh
%wheel ALL=(ALL) NOPASSWD: /usr/bin/tee /sys/class/drm/card*/device/pp_od_clk_voltage
%wheel ALL=(ALL) NOPASSWD: /usr/bin/tee /sys/class/drm/card*/device/power_dpm_force_performance_level
WRAPPER
  chmod 440 "$pkgdir/etc/sudoers.d/ryzenadj-gtk"

  # make /etc/ryzenadj-gtk directory so the app can save settings
  install -d -m775 -o root -g wheel "$pkgdir/etc/ryzenadj-gtk"

  # build a simple executable script in /usr/bin to run the app
  install -d "$pkgdir/usr/bin"
  cat <<WRAPPER > "$pkgdir/usr/bin/ryzenadj-gtk"
#!/bin/sh
export PYTHONPATH="/usr/share/ryzenadj-gtk\${PYTHONPATH:+:\$PYTHONPATH}"
exec /usr/bin/python3 /usr/share/ryzenadj-gtk/app.py "\$@"
WRAPPER
  chmod +x "$pkgdir/usr/bin/ryzenadj-gtk"
}
