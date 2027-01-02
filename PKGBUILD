pkgname=hylki-bin
pkgver=2.4.1
pkgrel=1
pkgdesc="GNOME-native email client built with Rust, GTK4 and libadwaita (binary release)"
arch=('x86_64')
url="https://github.com/hyprlab/hylki"
license=('AGPL-3.0-or-later')
depends=(
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'graphene'
  'gtk4>=4.14'
  'libadwaita>=1.7'
  'libgcc'
  'libsoup3'
  'openssl'
  'pango'
  'poppler-glib'
  'wayland'
  'webkitgtk-6.0>=2.44'
)
optdepends=(
  'gnome-control-center: manage GNOME Online Accounts'
  'gnupg: OpenPGP and S/MIME support'
  'nautilus-python: attach files from GNOME Files'
  'org.freedesktop.secrets: store credentials and the mail cache key'
  'xdg-utils: open sign-in links when the desktop portal is unavailable'
)
provides=("hylki=${pkgver}")
conflicts=('hylki' 'hylki-git')
options=('!debug' '!strip')
_release="https://github.com/hyprlab/hylki/releases/download/v${pkgver}"
source=("${_release}/hylki-${pkgver}-arch-x86_64.tar.zst")
sha256sums=('09aae44740518fc473c6cdc6424f983caf195460d28914c77c8eb5591c2c2e0c')

package() {
  cd "hylki-${pkgver}-arch-x86_64"
  install -Dm755 bin/hylki "${pkgdir}/usr/bin/hylki"
  cp -r share "${pkgdir}/usr/"
}
