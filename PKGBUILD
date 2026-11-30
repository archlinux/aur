pkgname=pock-bin
_name=pock
pkgver=0.3.0
pkgrel=1
pkgdesc="Fast translator popup for X11 desktops like dwm, with a command line and a local history (prebuilt)"
arch=('x86_64')
url="https://pock.saeed.cool"
license=('MIT')
depends=('alsa-lib' 'glibc' 'libgcc' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon-x11')
options=('!debug')
optdepends=('tesseract: read text on screen'
            'tesseract-data-eng: read english text on screen'
            'tesseract-data-ara: read arabic text on screen'
            'espeak-ng: offline pronunciation')
provides=("$_name")
conflicts=("$_name")
source=("https://github.com/saeeedhany/pock/releases/download/v$pkgver/$_name-v$pkgver-$CARCH-linux.tar.gz")
sha256sums=('2376b71fc62082243adc0bf5bf9df1e6da46d46179eaf250030c9c88f7cdb4eb')

package() {
  cd "$_name-v$pkgver-$CARCH-linux"
  install -Dm755 pock "$pkgdir/usr/bin/pock"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
