# Maintainer: takase1121 <takase1121 at proton dot me>

pkgname=rapl-power-limit
pkgver=1.0.0
pkgrel=1
pkgdesc="Set Intel CPU power limits to match the active power profile"
arch=('any')
url="https://github.com/takase1121/rapl-power-limit"
license=('MIT')
depends=('bash' 'systemd')
optdepends=('power-profiles-daemon: switch power profiles from the desktop')
backup=('etc/rapl-power-limit.conf')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('cda2fbbdcc60141098bd3d59270b9a9591df1bb7b68a0406dabda346c5dde7d1')

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 rapl-power-limit -t "$pkgdir/usr/bin"
  install -Dm644 rapl-power-limit.conf -t "$pkgdir/etc"
  install -Dm644 rapl-power-limit.service rapl-power-limit.path -t "$pkgdir/usr/lib/systemd/system"
  install -Dm644 90-rapl-power-limit.rules -t "$pkgdir/usr/lib/udev/rules.d"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
