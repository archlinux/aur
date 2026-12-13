# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bawk-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="Fast POSIX awk written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bawk"
license=('MIT')
provides=('bawk')
conflicts=('bawk')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bawk-0.1.2-linux-x64-baseline.tar.gz::https://anoma.ly/release/bawk/files/c8f568baedc8a732e264abe4e2460114982a794bf815c5e3b71d34a62dd6fb3c/bawk-0.1.2-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('c8f568baedc8a732e264abe4e2460114982a794bf815c5e3b71d34a62dd6fb3c')
source_aarch64=("bawk-0.1.2-linux-arm64.tar.gz::https://anoma.ly/release/bawk/files/b7223cd1b1fb594312a0338154a86e95b0a9485d502b78d2a84e16596f5fa994/bawk-0.1.2-linux-arm64.tar.gz")
sha256sums_aarch64=('b7223cd1b1fb594312a0338154a86e95b0a9485d502b78d2a84e16596f5fa994')

package() {
  install -Dm755 "$srcdir/bawk" "$pkgdir/usr/bin/bawk"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
