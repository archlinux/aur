# Maintainer: tee < teeaur at duck dot com >
pkgname=eidos-lite-bin
pkgver=0.47.1
pkgrel=1
pkgdesc="A single-file relational spreadsheet for you and your agent, built on standard SQLite"
arch=(x86_64)
url="https://eidos.space"
license=('AGPL-3.0-or-later')
depends=('glib2' 'cairo' 'gtk3' 'hicolor-icon-theme')
_src="https://github.com/mayneyao/eidos"
source=("$_src/releases/download/lite-v$pkgver/Eidos.Lite-$pkgver-linux-amd64.deb")
b2sums=('6f61d42a26f8917aee29a667d9122614dba3e6946476f1a473585fc2b3083d861ab41d1140fb45a9cbfb2fbaee4fe755887a083d86f28dbc81322aabd5d7137e')

package(){
  tar -xf data.tar.xz -C "$pkgdir"
}
