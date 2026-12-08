pkgname=pock-bin
_name=pock
pkgver=0.4.0
pkgrel=1
pkgdesc="Fast translator popup for Linux desktops, X11 and Wayland, with a command line and a local history (prebuilt)"
arch=('x86_64')
url="https://pock.saeed.cool"
license=('MIT')
depends=('alsa-lib' 'glibc' 'libgcc' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11')
options=('!debug')
optdepends=('tesseract: read text on screen'
            'tesseract-data-eng: read english text on screen'
            'tesseract-data-ara: read arabic text on screen'
            'espeak-ng: offline pronunciation')
provides=("$_name")
conflicts=("$_name")
source=("https://github.com/saeeedhany/pock/releases/download/v$pkgver/$_name-v$pkgver-$CARCH-linux.tar.gz")
sha256sums=('fae4be09b42ed6d478af341210f2bccf6f7570fc6641de6c21c34f02ba1e02e2')

package() {
  cd "$_name-v$pkgver-$CARCH-linux"
  install -Dm755 pock "$pkgdir/usr/bin/pock"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
