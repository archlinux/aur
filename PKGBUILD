pkgname=pock-bin
_name=pock
pkgver=0.2.0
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
sha256sums=('a5b8efa2bd93fad4f56a94427564a64e59af3a3ab033f390139cbb4663db5d37')

package() {
  cd "$_name-v$pkgver-$CARCH-linux"
  install -Dm755 pock "$pkgdir/usr/bin/pock"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
