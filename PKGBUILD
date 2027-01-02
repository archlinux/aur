# Maintainer: Orazio Briante <obriante at users dot noreply dot github dot com>
# SPDX-FileCopyrightText: 2027 Orazio Briante
# SPDX-License-Identifier: GPL-3.0-or-later

pkgname=vectorfrost-gtk-theme
pkgver=1.0.0
pkgrel=1
pkgdesc='Light GTK 3, GTK 4 and GNOME Shell theme with teal accents'
arch=('any')
url='https://github.com/obriante/VectorFrost-Theme'
license=('GPL-3.0-or-later')
optdepends=('gtk3: GTK 3 application styling'
            'gtk4: GTK 4 application styling'
            'gnome-shell-extensions: apply the Shell style with User Themes')
source=("$url/releases/download/v$pkgver/VectorFrost-Theme-$pkgver.zip")
sha256sums=('e9cf782dc4d0ba664ff45ecb6038cd16d4abcc9caeccd55aafe2ad5204d2f75b')

package() {
  cd VectorFrost
  install -d "$pkgdir/usr/share/themes/VectorFrost"
  cp -r index.theme controls.css gtk-3.0 gtk-4.0 gnome-shell "$pkgdir/usr/share/themes/VectorFrost/"
  install -Dm644 AUTHOR -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
