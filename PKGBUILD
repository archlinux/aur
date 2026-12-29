pkgname=trackr-bin
pkgver=0.5.2
pkgrel=1
pkgdesc='Self-hosted GTK4 news reader for the subjects you follow (prebuilt)'
arch=('x86_64')
url='https://github.com/kristyancarvalho/trackr'
license=('GPL-3.0-only')
depends=('glibc' 'glib2' 'gtk4' 'libadwaita' 'cairo' 'pango' 'gdk-pixbuf2' 'graphene' 'hicolor-icon-theme')
optdepends=('trackr-server: run the server on this computer')
provides=("trackr=$pkgver")
conflicts=('trackr')
options=('!debug' '!strip')
source=("$url/releases/download/v$pkgver/trackr-$pkgver-x86_64.tar.gz")
sha256sums=('57f4ba555c9c03f49b72203c26de79aeca3223042d553809923af95b9275380a')

package() {
  cp -a --no-preserve=ownership "$srcdir/usr" "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/trackr" "$pkgdir/usr/share/licenses/$pkgname"
}
