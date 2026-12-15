# Maintainer: tee < teeaur at duck dot com >
pkgname=eidos-lite-bin
pkgver=0.44.1
pkgrel=1
pkgdesc="A single-file relational spreadsheet for you and your agent, built on standard SQLite"
arch=(x86_64)
url="https://eidos.space"
license=('AGPL-3.0-or-later')
depends=('glib2' 'cairo' 'gtk3' 'hicolor-icon-theme')
_src="https://github.com/mayneyao/eidos"
source=("$_src/releases/download/lite-v$pkgver/Eidos.Lite-$pkgver-linux-amd64.deb")
b2sums=('f4144ddc07faff015428f91de8a9fc75c59cbb013df9bddba67f904920cd01796b98fe3f95101112f22577405e730a55b4d795213375cb4530d680b8a52a8090')

package(){
  tar -xf data.tar.xz -C "$pkgdir"
}
