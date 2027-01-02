# Maintainer: Orazio Briante <obriante at users dot noreply dot github dot com>
# SPDX-FileCopyrightText: 2027 Orazio Briante
# SPDX-License-Identifier: GPL-3.0-or-later

pkgname=vectorfrost-cursors
pkgver=1.0.0
pkgrel=2
pkgdesc='Xcursor theme in eight sizes with animated wait and progress indicators'
arch=('any')
url='https://github.com/obriante/VectorFrost-Cursors'
license=('GPL-3.0-or-later')
depends=('adwaita-icon-theme')
makedepends=('python-cairo')
checkdepends=('libxcursor')
optdepends=('vectorfrost-gtk-theme: matching GTK 3 and GTK 4 application styles'
            'vectorfrost-gnome-shell-theme: matching GNOME Shell panel and Quick Settings'
            'vectorfrost-icon-theme: matching application, folder and file icons')
source=("VectorFrost-Cursors-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('71de24424416805bcb423c79ac30d64dbe305ba5d19e6c20ed0db0019ec693cd')

build() {
  cd "VectorFrost-Cursors-$pkgver"
  # The generator needs a fresh output directory on repeated builds.
  rm -rf -- "${srcdir:?}/VectorFrost-Cursors"
  python -IB tools/cursors.py "$srcdir/VectorFrost-Cursors"
}

check() {
  cd "VectorFrost-Cursors-$pkgver"
  python -IB tools/check_cursors.py "$srcdir/VectorFrost-Cursors"
}

package() {
  cd "VectorFrost-Cursors-$pkgver"
  install -d "$pkgdir/usr/share/icons"
  cp -a "$srcdir/VectorFrost-Cursors" "$pkgdir/usr/share/icons/"
  install -Dm644 AUTHOR -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
