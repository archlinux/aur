# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: aksr <aksr at t-com dot me>
# Contributor: Stefan Husmann <stefan-husmann@t-online.de>

_name=diakonos
pkgname="$_name"-git
pkgver=0.10.0.r44.g4031344
pkgrel=2
pkgdesc="A Linux console text editor for the masses."
arch=('any')
url="https://git.sr.ht/~pistos/diakonos"
license=('MIT')
depends=('ruby' 'ruby-curses' 'ruby-language_server-protocol')
makedepends=('git')
provides=("$_name")
conflicts=("$_name")

source=("git+$url#branch=master")
md5sums=('SKIP')

pkgver() {
  cd "$srcdir/$_name"
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$srcdir/$_name"
  sed -i 's+sitelibdir+vendorlibdir+' install.rb
}

package() {
  cd "$srcdir/$_name"
  ruby install.rb --dest-dir "$pkgdir" --prefix /usr --conf-dir /etc
  install -Dm644 LICENCE "$pkgdir"/usr/share/licenses/"$pkgname"/MIT
}

