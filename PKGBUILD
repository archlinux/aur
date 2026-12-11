# Maintainer: Adrian Petrescu <adrian@apetre.sc>

pkgname=hexgui
pkgver=0.9.4
pkgrel=1
pkgdesc='SGF editor and engine client for the board game Hex'
arch=('any')
url='https://github.com/apetresc/hexgui'
license=('GPL-3.0-or-later')
depends=('bash' 'hicolor-icon-theme' 'java-runtime')
makedepends=('apache-ant' 'java-environment')
source=("$pkgname-$pkgver.tar.gz::https://github.com/apetresc/hexgui/archive/v$pkgver.tar.gz"
        'hexgui'
        'hexgui.xml'
        'hexgui.desktop')
sha256sums=('902ebcdf46ac9b90fec6ebd2e24e8d12f2fb291ea4ef711abe407f13c4301eb8'
            '950ac59d2141b358a372cfac4b5c6f9b99517456c23248bc83f4d3636f7a9c4c'
            'a488ef41b6bdd288730a5140a6593aeb7e405b0d6f707d2c49ae35fc5a918d80'
            '7692f1abec5af5e55ceaf769b61dcc43f81a744483b9b604bb6da8bb2e76e153')

build() {
  cd $pkgname-$pkgver

  ant
}

check() {
  cd $pkgname-$pkgver
  bin/hexgui -version
}

package() {
  install -Dm644 $pkgname-$pkgver/lib/hexgui.jar "$pkgdir"/usr/share/java/hexgui/hexgui.jar
  install -Dm755 hexgui "$pkgdir"/usr/bin/hexgui
  install -Dm644 $pkgname.desktop "$pkgdir"/usr/share/applications/$pkgname.desktop
  install -Dm644 $pkgname.xml "$pkgdir"/usr/share/mime/packages/$pkgname.xml
  install -Dm644 $pkgname-$pkgver/src/hexgui/images/hexgui.svg "$pkgdir"/usr/share/icons/hicolor/scalable/apps/hexgui.svg
}
