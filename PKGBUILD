# Maintainer: Luna Jernberg <lunajernberg@gnome.org>


pkgname=gnome-multimedia
pkgver=0.4.0
pkgrel=1
pkgdesc="Easily find live radio programs based on geographical location of radio broadcasters on the Internet"
arch=('x86_64')
url="https://www.gnomemedia.org"
license=(GPL-3.0-only)
depends=('libchamplain' 'geoclue' 'gst-plugins-base' 'gst-plugins-bad' 'geocode-glib-2' 'goocanvas2')
makedepends=('intltool' 'itstool' 'python' 'meson')
conflicts=('gnome-internet-radio-locator')
replaces=('gnome-internet-radio-locator')
source=(http://www.gnomemedia.org/src/gnome-multimedia-0.4.0.tar.xz)
sha256sums=('b895314527e862bd7714fa7a8e439c253aa40c28e3726fe1cbf1cf2def259e51')

prepare() {
  # Only needed if the project uses downloadable Meson subprojects
  meson subprojects download --sourcedir="$pkgname-$pkgver"
}

build() {
  arch-meson "$pkgname-$pkgver" build
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}

