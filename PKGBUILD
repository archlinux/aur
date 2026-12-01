# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=rigby2d
pkgname=rigby2d-bin
pkgver=0.6.2
pkgrel=1
pkgdesc="2D skeletal animation editor for games and films"
arch=('x86_64')
url="https://github.com/jaisurya-dev-art/$_pkgname"
license=('MIT' 'Apache-2.0')
depends=('glib2' 'gtk3' 'gdk-pixbuf2' 'cairo' 'dbus' 'webkit2gtk-4.1' 'libsoup3' 'libgcc')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!debug')
source=("$_pkgname-$pkgver.deb::https://github.com/jaisurya-dev-art/$_pkgname/releases/download/v$pkgver/Rigby2D_${pkgver}_amd64.deb"
        "LICENSE-MIT-$pkgver::https://raw.githubusercontent.com/jaisurya-dev-art/$_pkgname/v$pkgver/LICENSE-MIT"
        "LICENSE-APACHE-$pkgver::https://raw.githubusercontent.com/jaisurya-dev-art/$_pkgname/v$pkgver/LICENSE-APACHE")
sha256sums=('4d13748156097c2032a514ca6927cdb7f878311d44d4b5576d687becc4043e26'
            '2c3f5813600926e1aa318a3b90f7efdbbcd6f45f9092647c86c1f367ab034bc6'
            'b40930bbcf80744c86c46a12bc9da056641d722716c378f5659b9e555ef833e1')

prepare() {
  cd "$srcdir"
  mkdir deb && cd deb
  bsdtar -xf "../$_pkgname-$pkgver.deb" data.tar.gz
  tar -xzf data.tar.gz
}

package() {
  cp -a "$srcdir/deb/usr" "$pkgdir/"
  install -Dm644 "$srcdir/LICENSE-MIT-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 "$srcdir/LICENSE-APACHE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
