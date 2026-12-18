# Maintainer: toxdes <hi@toxdes.com>
pkgname=quectop-git
pkgver=0.2.0
pkgrel=1
pkgdesc="Lightweight Linux resource monitor"
arch=('x86_64' 'aarch64')
url='https://github.com/toxdes/quectop'
license=('MIT')
provides=("quectop=${pkgver}")
conflicts=('quectop')
makedepends=('git')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/quectop"
  printf '%s.r%s.g%s\n' "$(cat VERSION)" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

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
