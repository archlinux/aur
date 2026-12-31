# Maintainer: Marley <warburtonmarley@proton.me>
pkgname=fastflowlm-gtk
pkgver=2.5.9
pkgrel=1
pkgdesc="A clean GTK4 and Libadwaita desktop chat app for FastFlowLM"
arch=('any')
url="https://github.com/marleylinux/FastFlowLM-gtk"
license=('MIT')
install="fastflowlm-gtk.install"
depends=('python>=3.11' 'python-gobject' 'gtk4>=4.16' 'libadwaita>=1.6' 'libsoup3' 'gtksourceview5' 'python-psutil' 'fastflowlm' 'xrt-plugin-amdxdna')
optdepends=('polkit: Automatic memlock setup via pkexec')
source=("$pkgname-$pkgver.tar.gz::https://github.com/marleylinux/FastFlowLM-gtk/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('eda611eceedb6ed44a0dd11a74a1a12477491653a927c2264cae2ced3af8bd02')

package() {
  cd "$srcdir/FastFlowLM-gtk-$pkgver"

  # install Python modules
  install -d "$pkgdir/usr/share/fastflowlm-gtk"
  install -m644 src/*.py "$pkgdir/usr/share/fastflowlm-gtk/"
  chmod 755 "$pkgdir/usr/share/fastflowlm-gtk/app.py"
  python -m compileall -q -f -d /usr/share/fastflowlm-gtk "$pkgdir/usr/share/fastflowlm-gtk"

  # install model avatars and app assets
  install -d "$pkgdir/usr/share/fastflowlm-gtk/assets"
  cp -R src/assets/. "$pkgdir/usr/share/fastflowlm-gtk/assets/"
  find "$pkgdir/usr/share/fastflowlm-gtk/assets" -type d -exec chmod 755 {} +
  find "$pkgdir/usr/share/fastflowlm-gtk/assets" -type f -exec chmod 644 {} +

  # install hicolor launcher icons
  for size in 16 24 32 48 64 128 256 512; do
    install -d "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
    install -m644 "src/assets/icons/${size}x${size}/com.marley.FastFlowLM-gtk.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/com.marley.FastFlowLM-gtk.png"
  done

  # install desktop launcher
  install -Dm644 "com.marley.FastFlowLM-gtk.desktop" "$pkgdir/usr/share/applications/com.marley.FastFlowLM-gtk.desktop"

  # install license
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/fastflowlm-gtk/LICENSE"

  # install memlock limits config
  install -d "$pkgdir/etc/security/limits.d"
  cat <<WRAPPER > "$pkgdir/etc/security/limits.d/99-fastflowlm-gtk.conf"
* - memlock unlimited
WRAPPER
  chmod 644 "$pkgdir/etc/security/limits.d/99-fastflowlm-gtk.conf"

  # create executable wrapper
  install -d "$pkgdir/usr/bin"
  cat <<WRAPPER > "$pkgdir/usr/bin/fastflowlm-gtk"
#!/bin/sh
export PYTHONPATH="/usr/share/fastflowlm-gtk\${PYTHONPATH:+:\$PYTHONPATH}"
exec /usr/bin/python3 /usr/share/fastflowlm-gtk/app.py "\$@"
WRAPPER
  chmod 755 "$pkgdir/usr/bin/fastflowlm-gtk"
}
