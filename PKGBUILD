# Maintainer: tee < teeaur at duck dot com >
pkgname=eidos-lite-bin
pkgver=0.41.0
pkgrel=1
pkgdesc="A single-file relational spreadsheet for you and your agent, built on standard SQLite"
arch=(x86_64)
url="https://eidos.space"
license=('AGPL-3.0-or-later')
depends=('glib2' 'cairo' 'gtk3' 'hicolor-icon-theme')
_src="https://github.com/mayneyao/eidos"
source=("$_src/releases/download/lite-v$pkgver/Eidos.Lite-$pkgver-linux-amd64.deb")
b2sums=('b2b70f9a77e56e4001b38183d9d16493e2cee47d9cf49aec4314d2e1be42f0ecdf2658bfbf78cb2d3d5f3a4712530eee32472803e86f6f914f12c5ee3312daa5')

package(){
  tar -xf data.tar.xz -C "$pkgdir"
}
