# Maintainer:  mrxx <mrxx at cyberhome dot at>

pkgname=beebeep-bin
pkgver=6.0.3
pkgrel=1
pkgdesc="Secure LAN messenger and file sender (binary version)"
arch=('x86_64')
url="https://www.beebeep.net"
license=('GPL3')
conflicts=('beebeep')
depends=('qt6-multimedia' 'lsp-plugins-gst')
source=("https://sourceforge.net/projects/beebeep/files/Linux/beebeep_$pkgver-1_amd64.deb")
sha256sums=('85fceabe392ec84441aff0068aacbf1f24475c9ca0c4dbf4777ae6be0c7176d6')

prepare() {
    bsdtar xf data.tar.xz
}

package() {
  install -d $pkgdir/usr/bin
  cp -r $srcdir/usr $pkgdir/
  ln -fs /usr/lib/beebeep/beebeep "$pkgdir/usr/bin/beebeep"
}
