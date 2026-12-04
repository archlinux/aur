# Maintainer: Carlos Prieto Ortiz <prietus@live.com>

pkgname=rivernify
pkgver=0.1.0
pkgrel=1
pkgdesc='Notifications and a notification centre for river and rivermonad: banners, a pile that spreads into a list, springs'
url='https://github.com/prietus/rivernify'
arch=('any')
license=('BSD-3-Clause')
depends=('python' 'python-gobject' 'python-cairo' 'gtk4' 'gtk4-layer-shell' 'gdk-pixbuf2')
optdepends=('rivermonad: a click goes to the window, the focus dismisses, the workspaces with notifications'
            'river-fx: blur behind the cards'
            'libnotify: notify-send')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('785552f26f0a049ee1e0651125c0c0e2660f2648d1e38bb1d90b305408fb8df8')

package() {
  cd $pkgname-$pkgver
  install -Dm755 rivernify -t "$pkgdir/usr/bin"
  install -Dm644 examples/config.json examples/style.css -t "$pkgdir/usr/share/doc/$pkgname/examples"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
