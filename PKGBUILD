# Maintainer: Benjamin Abendroth <braph93@gmx.de>

pkgname=nbfc-waybar
# The GitHub repo is named waybar-nbfc, so the release tarball unpacks into
# waybar-nbfc-<pkgver>, not <pkgname>-<pkgver>.
_github_repo=waybar-nbfc
pkgver=1.0.0
pkgrel=1
pkgdesc="Waybar Custom Module for NBFC-Linux"
arch=('i686' 'x86_64')
url="https://github.com/nbfc-linux/waybar-nbfc"
license=('GPL-3.0-or-later')
makedepends=('meson')
depends=('waybar')
source=("$pkgname-$pkgver.tar.gz::https://github.com/nbfc-linux/waybar-nbfc/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('7c8ba19d1044bab464d0d80e586601edff4b392df3f4dc131330b96c58b94a7e')

build() {
	cd "${srcdir}/${_github_repo}-${pkgver}"

  meson setup build --prefix=/usr
  meson compile -C build
}

package() {
	cd "${srcdir}/${_github_repo}-${pkgver}"

  DESTDIR="$pkgdir" meson install -C build
}

# vim:set ts=2 sw=2 et:
