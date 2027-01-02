# Maintainer: Orazio Briante <obriante at users dot noreply dot github dot com>
# SPDX-FileCopyrightText: 2027 Orazio Briante
# SPDX-License-Identifier: GPL-3.0-or-later

pkgname=vectorfrost-icon-theme
pkgver=1.0.0
pkgrel=2
pkgdesc='Scalable GNOME icons for applications, folders and file types'
arch=('any')
url='https://github.com/obriante/VectorFrost-Icons'
license=('GPL-3.0-or-later')
depends=('adwaita-icon-theme' 'hicolor-icon-theme')
optdepends=('vectorfrost-gtk-theme: matching GTK 3 and GTK 4 application styles'
            'vectorfrost-gnome-shell-theme: matching GNOME Shell panel and Quick Settings'
            'vectorfrost-cursors: matching Xcursor pointers')
source=("$url/releases/download/v$pkgver/VectorFrost-Icons-$pkgver.zip")
sha256sums=('e3f18ec291296e3ee80b79786694ab0f1da3ede4ced60f6bb931022ae0e61089')

package() {
  cd VectorFrost
  install -d "$pkgdir/usr/share/icons/VectorFrost"
  cp -r index.theme scalable "$pkgdir/usr/share/icons/VectorFrost/"
  install -Dm644 AUTHOR -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
