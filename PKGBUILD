# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bawk-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Fast POSIX awk written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bawk"
license=('MIT')
provides=('bawk')
conflicts=('bawk')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bawk-0.1.1-linux-x64-baseline.tar.gz::https://anoma.ly/release/bawk/files/6e9f7dabe571860dd252eeec56b997b0aeec988f9e37d87f698abdb2f0ad204f/bawk-0.1.1-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('6e9f7dabe571860dd252eeec56b997b0aeec988f9e37d87f698abdb2f0ad204f')
source_aarch64=("bawk-0.1.1-linux-arm64.tar.gz::https://anoma.ly/release/bawk/files/bc77132b4dd0be7a8e9174ca2f15092733093e243653183cd462f38d157c1bb0/bawk-0.1.1-linux-arm64.tar.gz")
sha256sums_aarch64=('bc77132b4dd0be7a8e9174ca2f15092733093e243653183cd462f38d157c1bb0')

package() {
  install -Dm755 "$srcdir/bawk" "$pkgdir/usr/bin/bawk"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
