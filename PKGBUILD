# Maintainer: Carlos Prieto Ortiz <prietus@live.com>

pkgname=themelet
pkgver=0.1.0
pkgrel=1
pkgdesc='The look of a river + rivermonad desktop in a window: accent colour, shadows, and the effects of river-fx'
url='https://github.com/prietus/themelet'
arch=('any')
license=('BSD-3-Clause')
depends=('python' 'python-gobject' 'gtk4' 'rivermonad>=0.9.0')
optdepends=('river-fx: rounded corners, blur, glow and glass'
            'rivermonad-dotfiles: the `theme` script that changes the accent colour')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('530e3c13638fd5fbadd731c401a7596ced848adc1bf3f162e76330a9d230f191')

package() {
  cd $pkgname-$pkgver
  install -Dm755 themelet -t "$pkgdir/usr/bin"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
