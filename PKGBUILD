# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=convey
pkgver=51.1
pkgrel=1
pkgdesc="Email application built around conversations for the GNOME desktop."
arch=('x86_64')
url="https://gitlab.gnome.org/donnybeelo/convey"
license=(
  'CC-BY-3.0'
  'CC-BY-SA-3.0'
  'LGPL-2.1-or-later'
)
depends=(
  'evolution-data-server'
  'enchant'
  'folks'
  'gcr-4'
  'gmime3'
  'gnome-online-accounts'
  'gst-plugins-bad-libs'
  'gstreamer'
  'gtk4'
  'icu'
  'iso-codes'
  'json-glib'
  'libadwaita'
  'libgee'
  'libgoa'
  'libical'
  'libpeas-2'
  'libsecret'
  'libsoup3'
  'libstemmer'
  'libunwind'
  'libxml2'
  'libytnef'
  'org.freedesktop.secrets'
  'snowball'
  'sqlite'
  'webkitgtk-6.0'
)
makedepends=(
  'git'
  'gobject-introspection'
  'itstool'
  'meson'
  'vala'
)
checkdepends=(
  'appstream'
  # 'aspell'
  'desktop-file-utils'
  # 'hspell'
  # 'hunspell'
  # 'libvoikko'
  # 'nuspell'
  # 'xorg-server-xvfb'
)
conflicts=('geary')
source=("git+https://gitlab.gnome.org/donnybeelo/convey.git#tag=${pkgver}-1")
sha256sums=('5edf3fd89400cca5101d4097301facafe7489ab8579890458041151382cce525')

build() {
  arch-meson "$pkgname" build -Dprofile=release
  meson compile -C build
}

check() {
  # export LIBGL_ALWAYS_SOFTWARE=1
  # xvfb-run -a dbus-run-session -- meson test -C build --no-stdsplit --no-rebuild --print-errorlogs

  appstreamcli validate --no-net build/desktop/net.donnybeelo.Convey.metainfo.xml
  desktop-file-validate build/desktop/*.desktop
}

package() {
  meson install -C build --no-rebuild --destdir "$pkgdir"
}
