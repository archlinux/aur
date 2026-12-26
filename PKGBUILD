pkgname=trackr-bin
pkgver=0.5.0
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
sha256sums=('9f1c4c47fbdd78c1370abd770a415f91258421d6d3358b52248e0b8c3cd9cb4d')

package() {
  cp -a --no-preserve=ownership "$srcdir/usr" "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/trackr" "$pkgdir/usr/share/licenses/$pkgname"
}
