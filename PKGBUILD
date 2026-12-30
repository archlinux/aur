# Maintainer:  mrxx <mrxx at cyberhome dot at>

pkgname=beebeep-bin
pkgver=6.0.4
pkgrel=1
pkgdesc="Secure LAN messenger and file sender (binary version)"
arch=('x86_64')
url="https://www.beebeep.net"
license=('GPL3')
conflicts=('beebeep')
depends=('qt6-multimedia' 'lsp-plugins-gst')
source=("https://sourceforge.net/projects/beebeep/files/Linux/beebeep_$pkgver-1_amd64.deb")
sha256sums=('0a00f8d0c041470d93c7ad6756270a2bc9b2859c0a7c9b3aa9ebf4b2700cf8a0')

prepare() {
    bsdtar xf data.tar.xz
}

package() {
  install -d $pkgdir/usr/bin
  cp -r $srcdir/usr $pkgdir/
  ln -fs /usr/lib/beebeep/beebeep "$pkgdir/usr/bin/beebeep"
}
