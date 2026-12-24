# Maintainer:  mrxx <mrxx at cyberhome dot at>

pkgname=beebeep-bin
pkgver=6.0.0
pkgrel=1
pkgdesc="Secure LAN messenger and file sender (binary version)"
arch=('x86_64')
url="https://www.beebeep.net"
license=('GPL3')
conflicts=('beebeep')
depends=('qt6-multimedia' 'lsp-plugins-gst')
source=("https://sourceforge.net/projects/beebeep/files/Linux/beebeep_$pkgver-1_amd64.deb")
sha256sums=('d4370a8da0816a6e03809b4c5afc7fce7902586da4ac9c44490468270a98aead')

prepare() {
    bsdtar xf data.tar.xz
}

package() {
  install -d $pkgdir/usr/bin
  cp -r $srcdir/usr $pkgdir/
  ln -fs /usr/lib/beebeep/beebeep "$pkgdir/usr/bin/beebeep"
}
