# Contributor: Guillaume ALAUX <Guillaume at ALAUX dot net>
# Maintainer: Jose Riha < jose 1711 gmail com >

pkgname=scrabble3d
pkgver=4.0.13
_commit=cf922e1d6aa18b1421bf017871678a06cfc44e5c
pkgrel=1
pkgdesc="Highly customizable Scrabble game (classic, SuperScrabble, 3D games), Qt6 rewrite"
arch=('x86_64' 'aarch64')
url="https://github.com/Scrabble3D/4.0"
license=('GPL-3.0-only')
depends=('qt6-base' 'qt6-declarative' 'qt6-quick3d' 'qt6-shadertools')
source=("$pkgname-$pkgver.tar.gz::$url/archive/$_commit.tar.gz"
        "scrabble3d.desktop")
sha256sums=('00f2c52420406fc08f08f9423e5ed5e10a4bb1fdb6352e731e7ac761342b92b1'
            '2de28e6c8117036c41ae306b9cd4581e991f9f77e4331be71ff2854bb5a581f5')

build() {
  cd "4.0-$_commit"
  qmake6 QScrabble.pro
  make
}

package() {
  cd "4.0-$_commit"
  install -Dm755 Scrabble3D "$pkgdir/usr/bin/Scrabble3D"
  install -Dm644 resources/about.png "$pkgdir/usr/share/pixmaps/scrabble3d.png"
  install -Dm644 "$srcdir/scrabble3d.desktop" "$pkgdir/usr/share/applications/scrabble3d.desktop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
