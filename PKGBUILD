pkgname=hylki-bin
pkgver=2.2.0
pkgrel=1
pkgdesc="GNOME email and calendar client (upstream binary)"
arch=('x86_64' 'aarch64')
url="https://hylki.hyprlab.co"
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
source_x86_64=("${_release}/hylki_${pkgver}-1_amd64.deb")
source_aarch64=("${_release}/hylki_${pkgver}-1_arm64.deb")
sha256sums_x86_64=('360bc250e364ee53ea699407f5670ba5830e18ce49dcc989fb23231eeb37ae97')
sha256sums_aarch64=('875d30e0b2b4278e57e15300b6818cfcdebeed60a1de5e26648af7159f13794c')

package() {
  bsdtar -xf data.tar.* -C "${pkgdir}" usr/bin/hylki usr/share/{applications,icons,locale,metainfo}
}
