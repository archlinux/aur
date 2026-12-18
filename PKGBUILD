# Maintainer: MCB-SMART-BOY <2720838051@qq.com>
pkgname=mcbtodo
pkgver=0.2.1
pkgrel=1
pkgdesc='Local-first task and workflow manager with a terminal interface'
arch=('x86_64' 'aarch64')
url='https://github.com/MCB-SMART-BOY/mcbtodo'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs')
makedepends=('cargo')
source=("$pkgname-$pkgver-source.tar.gz::$url/releases/download/v$pkgver/mcbtodo-$pkgver-source.tar.gz")
sha256sums=('2643a72e88d2e43db22d2dbb048408ee470be738122d525f99fc2443cde52133')

build() {
  cd "$srcdir/mcbtodo-$pkgver"
  cargo build --locked --release --target-dir target --bins \
    -p mcbtodo -p mcbtodo-daemon -p mcbtodo-worker
}

package() {
  cd "$srcdir/mcbtodo-$pkgver"

  install -Dm755 target/release/mcb "$pkgdir/usr/bin/mcb"
  install -Dm755 target/release/mcbtodo "$pkgdir/usr/bin/mcbtodo"
  install -Dm755 target/release/mcbtodo-daemon "$pkgdir/usr/bin/mcbtodo-daemon"
  install -Dm755 target/release/mcbtodo-worker "$pkgdir/usr/bin/mcbtodo-worker"
  install -Dm644 apps/mcbtodo-daemon/assets/mcbtodo-daemon.service \
    "$pkgdir/usr/lib/systemd/user/mcbtodo-daemon.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
