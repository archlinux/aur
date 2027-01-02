# Maintainer: Orazio Briante <obriante at users dot noreply dot github dot com>
# SPDX-FileCopyrightText: 2027 Orazio Briante
# SPDX-License-Identifier: GPL-3.0-or-later

pkgname=vectorfrost-gtk-theme
pkgver=1.1.0
pkgrel=3
pkgdesc='Light and dark GTK 3 and GTK 4 theme with teal accents'
arch=('any')
url='https://github.com/obriante/VectorFrost-GTK'
license=('GPL-3.0-or-later')
depends=('gtk3' 'gtk4')
optdepends=('vectorfrost-gnome-shell-theme: matching GNOME Shell panel and Quick Settings'
            'vectorfrost-icon-theme: matching application, folder and file icons'
            'vectorfrost-cursors: matching Xcursor pointers')
source=("$url/releases/download/v$pkgver/VectorFrost-GTK-$pkgver.zip")
sha256sums=('1c8e627029756e197a292359dbe28c00d8a8d1351ba76b828bbe8c3b6b56c05a')

package() {
  cd VectorFrost
  install -d "$pkgdir/usr/share/themes/VectorFrost"
  cp -r index.theme controls.css gtk-3.0 gtk-4.0 "$pkgdir/usr/share/themes/VectorFrost/"
  install -Dm644 AUTHOR -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
