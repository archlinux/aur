# Maintainer: Jason Edson <jaysonedson@gmail.com>

pkgname=meld-git
pkgver=3.24.0.478.g1438e8a8
pkgrel=1
pkgdesc="Meld is a visual diff and merge tool targeted at developers"
url="https://meldmerge.org/"
license=(GPL-2.0-or-later)
arch=(any)
depends=(
  dconf
  gdk-pixbuf2
  glib2
  gsettings-desktop-schemas
  gtk3
  gtksourceview4
  hicolor-icon-theme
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
source=("git+https://gitlab.gnome.org/GNOME/${pkgname%-git}.git"
        "Revert-Ensure-that-VC-state-is-available.patch")
sha256sums=(SKIP
            82d59229740719610ff3d204e0c21cfd5942282b48795ceffcdb56955f1eedde)

pkgver() {
  cd ${pkgname%-git}
  git describe --always | sed 's|-|.|g'
}

prepare() {
  cd ${pkgname%-git}

  # git revert --no-commit 097f18f735808994b4047f974700b2615343d745
  patch -Np1 -i ${srcdir}/Revert-Ensure-that-VC-state-is-available.patch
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
