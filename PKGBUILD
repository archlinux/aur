# Maintainer: tee < teeaur at duck dot com >
pkgname=eidos-lite-bin
pkgver=0.46.0
pkgrel=1
pkgdesc="A single-file relational spreadsheet for you and your agent, built on standard SQLite"
arch=(x86_64)
url="https://eidos.space"
license=('AGPL-3.0-or-later')
depends=('glib2' 'cairo' 'gtk3' 'hicolor-icon-theme')
_src="https://github.com/mayneyao/eidos"
source=("$_src/releases/download/lite-v$pkgver/Eidos.Lite-$pkgver-linux-amd64.deb")
b2sums=('0c918e45ef8fb38a4e243a6e20203f2604d503c9ded5089b369ce171260cce682f8a22adcc1f47dd7ea431a06e185356889dc0193e5af91797cb660f67752704')

package(){
  tar -xf data.tar.xz -C "$pkgdir"
}
