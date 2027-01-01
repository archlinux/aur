# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Stefan Husmann <stefan-husmann@t-online.de>
# Contributor: Frederic Bezies <fredbezies at gmail dot com>
# Contributor: Aaron DeVore <aaron.devore@gmail.com>
# Contributor: Michael Fellinger <m.fellinger@gmail.com>

pkgname=diakonos
pkgver=0.10.1
pkgrel=1
pkgdesc="A Linux console text editor for the masses."
arch=('any')
url="https://git.sr.ht/~pistos/diakonos"
license=('MIT')
depends=('ruby' 'ruby-curses' 'ruby-language_server-protocol')
makedepends=('git')
conflicts=("${pkgname}-git")

source=("git+$url#tag=v${pkgver}")
sha256sums=('4ca66dadd45e9a7d0fe9fe15fed61a5b8f6e97500bbcb04b73a74758ed22b901')

prepare() {
  cd "$pkgname"
  sed -i 's+sitelibdir+vendorlibdir+' install.rb
}

package() {
  cd "$pkgname"
  ruby install.rb --dest-dir "$pkgdir" --prefix /usr --conf-dir /etc
  install -D -m644 LICENCE "$pkgdir"/usr/share/licenses/"$pkgname"/MIT
}

