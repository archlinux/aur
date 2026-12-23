# Maintainer: musqz <hula-until-satin at duck dot com>
# Upstream author: Sajjad Abdollahzadeh <sajjad606 at gmail dot com>
pkgname=beautysolar-icon-theme
_themename=BeautySolar
pkgver=20261223
pkgrel=1
pkgdesc='Solar-look icon theme based on BeautyLine'
arch=('any')
url='https://github.com/musqz/beautysolar-icon-theme'
license=('GPL-3.0-only')
depends=('hicolor-icon-theme')
source=("$pkgname-$pkgver.tar.gz::https://github.com/musqz/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('fc4762237ea642c8e15a774ebc27ce4706f8272dbe12ecc3830374a69b3b13b0')

package() {
  install -dm755 "$pkgdir/usr/share/icons"
  cp -a "$srcdir/$pkgname-$pkgver/$_themename" "$pkgdir/usr/share/icons/$_themename"
  find "$pkgdir/usr/share/icons/$_themename" -type d -exec chmod 755 {} +
  find "$pkgdir/usr/share/icons/$_themename" -type f -exec chmod 644 {} +
}
