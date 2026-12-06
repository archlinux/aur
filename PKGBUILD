# Maintainer: Jason Edson <jaysonedson@gmail.com>

pkgname=meld-git
pkgver=3.24.0.479.g4243b18c
pkgrel=3
pkgdesc="Meld is a visual diff and merge tool targeted at developers"
url="https://meldmerge.org/"
license=(GPL-2.0-or-later)
arch=(any)
depends=(
  dconf
  gdk-pixbuf2
  glib2
  gsettings-desktop-schemas
  gtk4
  gtksourceview5
  hicolor-icon-theme
  libadwaita
  pango
  python
  python-cairo
  python-gobject
)
makedepends=(
  appstream
  git
  meson
  yelp-tools
)
provides=(meld)
conflicts=(
  meld
  meld-dev
)
source=("git+https://gitlab.gnome.org/GNOME/${pkgname%-git}.git")
sha256sums=(SKIP)

pkgver() {
  cd ${pkgname%-git}
  git describe --always | sed 's|-|.|g'
}

build() {
  arch-meson ${pkgname%-git} build
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "${pkgdir}"
}
