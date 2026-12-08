# Maintainer: Groctel <git@taxorubio.com>
# Contributor: josephgbr <rafael.f.f1@gmail.com>

_name="glib-networking"

pkgname="lib32-$_name"
pkgver=2.90.1
pkgrel=1
epoch=1
pkgdesc="Network extensions for GLib (32-bit)"
url="https://gitlab.gnome.org/GNOME/glib-networking"
arch=(x86_64)
license=(LGPL-2.1-or-later)
depends=(
    "gsettings-system-schemas"
    "lib32-glib2"
    "lib32-glibc"
    "lib32-gnutls"
    "lib32-libproxy"
    "$_name"
)
makedepends=(
    "git"
    "gsettings-desktop-schemas"
    "meson"
)
checkdepends=(ca-certificates)
source=("git+https://gitlab.gnome.org/GNOME/glib-networking.git#tag=${pkgver/[a-z]/.&}")
b2sums=('0634e65f0fe785b546e0aaaac2be65e1827484b32822f5a104bec05754353f0448fdc4c01c606f9ac012ca9e8c4c92810e6594d3fbe77a927bd5b7d924632947')

build() {
    arch-meson glib-networking build --cross-file lib32
    meson compile -C build
}

check() {
    meson test -vC build --print-errorlogs
}

package() {
    meson install -C build --destdir "$pkgdir"
    rm -r "$pkgdir"/usr/{lib,share}
}
