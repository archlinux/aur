pkgname=zest-wallpapers-extra
pkgver=0.1.0
pkgrel=1
pkgdesc="300 anime wallpapers for the Zest desktop, 2560x1440, adult characters in swimwear and lingerie"
arch=('any')
url="https://github.com/lemonxah/zest-wallpapers-extra"
license=('CC-BY-NC-4.0')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('0ac6b87d690cb83e3d97088ee07581c8f47c6e544b60a21eddfbe81cc4646608')

package() {
  cd "$pkgname-$pkgver"
  install -Dm644 -t "$pkgdir/usr/share/backgrounds/zest/extra" wallpapers/*.jpg
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
