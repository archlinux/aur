pkgname=zest-wallpapers
pkgver=0.1.0
pkgrel=1
pkgdesc="Default wallpapers of the Zest desktop, 2560x1440"
arch=('any')
url="https://github.com/lemonxah/zest-wallpapers"
license=('CC0-1.0')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('5c0bb71a8df6d75c4360fa8e2015c5bbe707ffa740f58a4b56efe4b05d19a239')

package() {
  cd "$pkgname-$pkgver"
  install -Dm644 -t "$pkgdir/usr/share/backgrounds/zest" wallpapers/*.jpg
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
