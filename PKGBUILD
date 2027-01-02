# Maintainer: Orazio Briante <obriante at users dot noreply dot github dot com>
# SPDX-FileCopyrightText: 2027 Orazio Briante
# SPDX-License-Identifier: GPL-3.0-or-later

pkgname=vectorfrost-gnome-shell-theme
pkgver=1.1.0
pkgrel=2
pkgdesc='GNOME Shell theme with a floating panel and teal Quick Settings'
arch=('any')
url='https://github.com/obriante/VectorFrost-Shell'
license=('GPL-3.0-or-later')
depends=('gnome-shell' 'gnome-shell-extensions')
optdepends=('vectorfrost-gtk-theme: matching GTK 3 and GTK 4 application styles'
            'vectorfrost-icon-theme: matching application, folder and file icons'
            'vectorfrost-cursors: matching Xcursor pointers')
source=("$url/releases/download/v$pkgver/VectorFrost-Shell-$pkgver.zip")
sha256sums=('7e27bee3f478b93b798c21aa957bad3c0924c71cbb0d0f7669dcad0780e2ef2c')

package() {
  cd VectorFrostPanel
  install -d "$pkgdir/usr/share/themes/VectorFrostPanel"
  cp -r gnome-shell "$pkgdir/usr/share/themes/VectorFrostPanel/"
  install -Dm644 AUTHOR -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
