# Maintainer: tee < teeaur at duck dot com >
pkgname=eidos-lite-bin
pkgver=0.42.0
pkgrel=1
pkgdesc="A single-file relational spreadsheet for you and your agent, built on standard SQLite"
arch=(x86_64)
url="https://eidos.space"
license=('AGPL-3.0-or-later')
depends=('glib2' 'cairo' 'gtk3' 'hicolor-icon-theme')
_src="https://github.com/mayneyao/eidos"
source=("$_src/releases/download/lite-v$pkgver/Eidos.Lite-$pkgver-linux-amd64.deb")
b2sums=('8adab226f34ac8e556b6d3649d4e597b744bb7ff1ec8e78c1ed6a96615d827fe2620e8dcf1968124c961dc0a80fdfe7121e45aa9820b94764764fb666a93a7c1')

package(){
  tar -xf data.tar.xz -C "$pkgdir"
}
