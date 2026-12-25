pkgname=trackr-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='GTK4 reader for Linux and open source news, with AI translation and summaries (prebuilt)'
arch=('x86_64')
url='https://github.com/kristyancarvalho/trackr'
license=('GPL-3.0-only')
depends=('glibc' 'glib2' 'gtk4' 'libadwaita' 'cairo' 'pango' 'gdk-pixbuf2' 'graphene' 'hicolor-icon-theme')
optdepends=('trackr-server: run the server on this computer')
provides=("trackr=$pkgver")
conflicts=('trackr')
options=('!debug' '!strip')
source=("$url/releases/download/v$pkgver/trackr-$pkgver-x86_64.tar.gz")
sha256sums=('dac3404a1621855bf7bd35518a0458c176ead503fc0b7fc515ef434390ccca7e')

package() {
  cp -a --no-preserve=ownership "$srcdir/usr" "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/trackr" "$pkgdir/usr/share/licenses/$pkgname"
}
