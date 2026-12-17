# Maintainer: tee < teeaur at duck dot com >
pkgname=eidos-lite-bin
pkgver=0.45.0
pkgrel=1
pkgdesc="A single-file relational spreadsheet for you and your agent, built on standard SQLite"
arch=(x86_64)
url="https://eidos.space"
license=('AGPL-3.0-or-later')
depends=('glib2' 'cairo' 'gtk3' 'hicolor-icon-theme')
_src="https://github.com/mayneyao/eidos"
source=("$_src/releases/download/lite-v$pkgver/Eidos.Lite-$pkgver-linux-amd64.deb")
b2sums=('8a0507c6d0f5bfafbc4a089aa330882694130db608f03a7c1b680127803423ea4cfcfffa13870f07e95f95fcd2330ac49723e44682dd9b3671c391a8aeaeb347')

package(){
  tar -xf data.tar.xz -C "$pkgdir"
}
