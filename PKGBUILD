# Maintainer: Orazio Briante <obriante at users dot noreply dot github dot com>
# SPDX-FileCopyrightText: 2027 Orazio Briante
# SPDX-License-Identifier: 0BSD

pkgname=vectorfrost-terminator
pkgver=1.0.2
pkgrel=1
pkgdesc='Dark Terminator color profile with a single interactive Zsh pane'
arch=('any')
url='https://github.com/obriante/VectorFrost-Terminator'
license=('GPL-3.0-or-later')
depends=('terminator' 'zsh' 'adwaita-fonts')
checkdepends=('python' 'python-configobj')
source=("$url/releases/download/v$pkgver/VectorFrost-Terminator-$pkgver.tar.gz")
sha256sums=('374ac477d796c47033e30bdc20b20243f8bfa6c308954487d9afd7385876bd85')

check() {
  cd "VectorFrost-Terminator-$pkgver"
  python -IB tests/test_terminator.py
}

package() {
  cd "VectorFrost-Terminator-$pkgver"
  install -Dm644 src/config "$pkgdir/usr/share/$pkgname/config"
  install -Dm644 README.md AUTHOR -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
