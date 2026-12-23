# Maintainer: musqz <hula-until-satin at duck dot com>
# Upstream author: Sajjad Abdollahzadeh <sajjad606 at gmail dot com>
pkgname=beautysolar-icon-theme
_themename=BeautySolar
pkgver=20261225
pkgrel=1
pkgdesc='Solar-look icon theme based on BeautyLine'
arch=('any')
url='https://github.com/musqz/beautysolar-icon-theme'
license=('GPL-3.0-only' 'MIT')
depends=('hicolor-icon-theme')
source=("$pkgname-$pkgver.tar.gz::https://github.com/musqz/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2a8480e0a69caddc5d1a3365ad13990914e596e8bd0def7e32585be66652f86d')

package() {
  install -dm755 "$pkgdir/usr/share/icons"
  cp -a "$srcdir/$pkgname-$pkgver/$_themename" "$pkgdir/usr/share/icons/$_themename"
  find "$pkgdir/usr/share/icons/$_themename" -type d -exec chmod 755 {} +
  find "$pkgdir/usr/share/icons/$_themename" -type f -exec chmod 644 {} +
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
    "$srcdir/$pkgname-$pkgver/$_themename/"COPYING.{luciole,noctalia}
}
