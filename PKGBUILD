# Maintainer: BurekOne <zaludjenik at hotmail dot com>
#
# The Ground Gives Way is by BtS (www.thegroundgivesway.com). This package only
# downloads the official release and runs it under Wine.

pkgname=tggw-linux
_pkgname=tggw
pkgver=2.6
pkgrel=1
pkgdesc="The Ground Gives Way, a freeware coffeebreak roguelike by BtS, run under Wine"
arch=('x86_64')
url="https://www.thegroundgivesway.com/"
license=('LicenseRef-freeware')
depends=('wine' 'xorg-xprop' 'ttf-liberation')
# The official download link for v2.6 (TGGW-v2_6.zip) from the game's download page.
source=("TGGW-v${pkgver/./_}.zip::https://www.thegroundgivesway.com/?ddownload=3016"
        'tggw.sh'
        'tggw.desktop'
        'tggw.svg')
noextract=("TGGW-v${pkgver/./_}.zip")
sha256sums=('e8b6f65dd717dd172a67be7e612e7e8e253d1f684119c7d8c60ad6d06c7575e0'
            '047ae99d19e95aaa5aaa3490ea01cc5d8564754045f4105dafedf52bb86cde14'
            '67facc2bf76235192099dbdbae699521247b37c3f3a39cb4b05ea26c86d5c56b'
            'fcc806664a26381e9bd6737d5448dc3342e394b82d9ddc12afa1a21cbaa671fa')

prepare() {
  rm -rf game && mkdir game
  bsdtar -xf "TGGW-v${pkgver/./_}.zip" -C game
}

package() {
  install -d "$pkgdir/opt/$_pkgname"
  install -m644 game/* "$pkgdir/opt/$_pkgname/"

  install -Dm755 tggw.sh "$pkgdir/usr/bin/tggw"
  install -Dm644 tggw.desktop "$pkgdir/usr/share/applications/tggw.desktop"
  install -Dm644 tggw.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/tggw.svg"
  install -Dm644 game/readme.txt game/reference.html -t "$pkgdir/usr/share/doc/$pkgname/"
}
