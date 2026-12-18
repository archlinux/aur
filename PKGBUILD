# Maintainer: toxdes <hi@toxdes.com>
pkgname=quectop
pkgver=0.2.0
pkgrel=1
pkgdesc="Lightweight Linux resource monitor"
arch=('x86_64' 'aarch64')
url='https://github.com/toxdes/quectop'
license=('MIT')
makedepends=('git')
source=("git+${url}.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
  cd "$srcdir/quectop"
  make quectop
}

package() {
  cd "$srcdir/quectop"
  install -Dm755 quectop "$pkgdir/usr/bin/quectop"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 packaging/system/quectop.service "$pkgdir/usr/lib/systemd/system/quectop.service"
  install -Dm644 packaging/user/quectop.service "$pkgdir/usr/lib/systemd/user/quectop.service"
  install -Dm644 packaging/sysusers.d/quectop.conf "$pkgdir/usr/lib/sysusers.d/quectop.conf"
  install -Dm644 packaging/tmpfiles.d/quectop.conf "$pkgdir/usr/lib/tmpfiles.d/quectop.conf"
}
