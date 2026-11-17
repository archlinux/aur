# Maintainer: Yo'av Moshe <archlinux@yoavmoshe.com>
pkgname=practal-bin
pkgver=14.3.0
pkgrel=1
pkgdesc="A practical fork of Fractal, the Matrix messaging app for GNOME"
arch=('x86_64')
url="https://github.com/bjesus/practal"
license=('GPL-3.0-or-later')
provides=('practal')
conflicts=('practal')
depends=(
  'dconf'
  'fontconfig'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'glycin'
  'glycin-gtk4'
  'graphene'
  'gst-plugins-bad-libs'
  'gst-plugins-base-libs'
  'gst-plugin-gtk4'
  'gstreamer'
  'gtk4'
  'gtksourceview5'
  'hicolor-icon-theme'
  'lcms2'
  'libadwaita'
  'libgcc'
  'libpipewire'
  'libseccomp'
  'libshumate'
  'libspelling'
  'libwebp'
  'openssl'
  'org.freedesktop.secrets'
  'pango'
  'sqlite'
)
optdepends=(
  'gst-plugins-good: for video support'
)
source=("practal-$pkgver-x86_64.tar.zst::https://github.com/bjesus/practal/releases/download/v$pkgver/practal-linux-x86_64.tar.zst")
sha256sums=('3c3738010613ff77ca373442aa665892f1781659be916ce2f8203524051eb39f')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"
}
