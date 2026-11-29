pkgname=pock-bin
_name=pock
pkgver=0.1.0
pkgrel=1
pkgdesc="Fast translator popup for X11 desktops like dwm, with a command line and a local history (prebuilt)"
arch=('x86_64')
url="https://pock.saeed.cool"
license=('MIT')
depends=('alsa-lib' 'glibc' 'libgcc')
options=('!debug')
optdepends=('tesseract: read text on screen'
            'tesseract-data-eng: read english text on screen'
            'tesseract-data-ara: read arabic text on screen'
            'espeak-ng: offline pronunciation')
provides=("$_name")
conflicts=("$_name")
source=("https://github.com/saeeedhany/pock/releases/download/v$pkgver/$_name-v$pkgver-$CARCH-linux.tar.gz")
sha256sums=('66549c3f5940b3b06be67a7fb496d5c28211326d99fbb3edb94d5de94064bc70')

package() {
  cd "$_name-v$pkgver-$CARCH-linux"
  install -Dm755 pock "$pkgdir/usr/bin/pock"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
