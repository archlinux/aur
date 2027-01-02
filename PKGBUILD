# Maintainer: Orazio Briante <obriante at users dot noreply dot github dot com>
# SPDX-FileCopyrightText: 2027 Orazio Briante
# SPDX-License-Identifier: 0BSD

pkgname=vectorfrost-gnome-terminal
pkgver=1.0.2
pkgrel=1
pkgdesc='Dark color profile for GNOME Terminal with per-user import and removal'
arch=('any')
url='https://github.com/obriante/VectorFrost-GNOME-Terminal'
license=('GPL-3.0-or-later')
depends=('gnome-terminal' 'glib2' 'dconf' 'bash' 'coreutils' 'diffutils')
checkdepends=('python' 'dbus')
source=("$url/releases/download/v$pkgver/VectorFrost-GNOME-Terminal-$pkgver.tar.gz")
sha256sums=('7d2e7cb8e4b39059527f9c88a18f76e98939f56ee4bf63812750d77fe278fd2a')

check() {
  cd "VectorFrost-GNOME-Terminal-$pkgver"
  python -IB tests/test_gnome_terminal.py
}

package() {
  cd "VectorFrost-GNOME-Terminal-$pkgver"
  install -Dm755 install.sh "$pkgdir/usr/share/$pkgname/install.sh"
  install -Dm644 src/terminal.dconf "$pkgdir/usr/share/$pkgname/src/terminal.dconf"
  install -d "$pkgdir/usr/bin"
  printf '%s\n' '#!/bin/sh' 'exec /usr/share/vectorfrost-gnome-terminal/install.sh "$@"' > "$pkgdir/usr/bin/$pkgname"
  chmod 755 "$pkgdir/usr/bin/$pkgname"
  install -Dm644 README.md AUTHOR -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
