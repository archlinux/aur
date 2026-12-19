# Maintainer: Phillip Dykman <phil.d324@gmail.com>
pkgname=stupidartnet-proxy
pkgver=1.0.0
pkgrel=1
pkgdesc='Art-Net hold-last-look proxy (freeze) for nodes that blank when the source disconnects, built on stupidartnet'
arch=('any')
url='https://github.com/H3mul/aur'
license=('MIT')
depends=('python' 'python-stupidartnet')
install=$pkgname.install
source=("$pkgname.py" "$pkgname.service" "$pkgname.env")
sha256sums=('606f254eb2d2db3f208149ee894bd7cfedee6a7475d69e0d64212f26799e1c05'
            '0aae01d7e6cff34b7bd75f1399e8b049fe157b730887eef626529d29867adced'
            '34b10369be972a6462aa52c3cdd0e72ccb13fb64f1f9991d95b74017316473ff')

package() {
  install -Dm755 "$pkgname.py" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "$pkgname.service" -t "$pkgdir/usr/lib/systemd/user"
  install -Dm644 "$pkgname.env" -t "$pkgdir/usr/share/$pkgname"
}
