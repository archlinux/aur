pkgname=hylki-bin
pkgver=2.3.2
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
  'openssl-3'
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
source=("${_release}/hylki_${pkgver}-1_amd64.deb")
sha256sums=('af761bf6944d89f020fd7364190f8ff725ee34cc1978fc7dac2eec771d2ee14f')

package() {
  bsdtar -xf data.tar.* -C "${pkgdir}" usr/bin/hylki usr/share/{applications,icons,locale,metainfo}
}
