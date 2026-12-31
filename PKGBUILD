# Maintainer: Marley <warburtonmarley@proton.me>
pkgname=launcher-gtk
pkgver=1.0.0
pkgrel=1
pkgdesc="A clean GTK4/Libadwaita Wayland application drawer and visual studio"
arch=('any')
url="https://github.com/marleylinux/launcher-gtk"
license=('GPL-3.0-only')
depends=('python>=3.11' 'python-gobject' 'python-cairo' 'gtk4>=4.16' 'libadwaita>=1.6' 'gtk4-layer-shell')
optdepends=(
  'wlr-randr: Monitor detection on wlroots compositors (River, Labwc, Wayfire, MangoWC, dwl)'
  'hyprlock: Screen lock action from the drawer footer on Hyprland (or swaylock, gtklock, waylock)'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/marleylinux/launcher-gtk/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('e8fb6027c7f90d449b56c81ea491ca6195a1f7ac6789a696424a1c46e47f967a')

package() {
  cd "$srcdir/$pkgname-$pkgver"

  # copy python files to the system share folder
  install -d "$pkgdir/usr/share/launcher-gtk"
  install -m644 src/*.py "$pkgdir/usr/share/launcher-gtk/"
  chmod 755 "$pkgdir/usr/share/launcher-gtk/app.py"
  python -m compileall -q -f -d /usr/share/launcher-gtk "$pkgdir/usr/share/launcher-gtk"

  # copy graphics and logos into assets
  install -d "$pkgdir/usr/share/launcher-gtk/assets"
  cp -R src/assets/. "$pkgdir/usr/share/launcher-gtk/assets/"
  find "$pkgdir/usr/share/launcher-gtk/assets" -type d -exec chmod 755 {} +
  find "$pkgdir/usr/share/launcher-gtk/assets" -type f -exec chmod 644 {} +

  # install hicolor launcher icons
  for size in 16 24 32 48 64 128 256 512; do
    install -d "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
    install -m644 "src/assets/icons/${size}x${size}/com.marley.launcher-gtk.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/com.marley.launcher-gtk.png"
  done

  # install desktop launcher
  install -Dm644 "com.marley.launcher-gtk.desktop" "$pkgdir/usr/share/applications/com.marley.launcher-gtk.desktop"

  # create executable wrapper in /usr/bin
  install -d "$pkgdir/usr/bin"
  cat <<WRAPPER > "$pkgdir/usr/bin/launcher-gtk"
#!/bin/sh
export PYTHONPATH="/usr/share/launcher-gtk\${PYTHONPATH:+:\$PYTHONPATH}"
exec /usr/bin/python3 /usr/share/launcher-gtk/app.py "\$@"
WRAPPER
  chmod 755 "$pkgdir/usr/bin/launcher-gtk"
}
