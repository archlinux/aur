# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bbat-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Syntax-highlighting file viewer with git marks and paging, in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('bbat')
conflicts=('bbat')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bbat-0.1.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/bbat/files/33d3fedb5711a92d859884d625bc4c3256f2dcb05962679132e0fbe841345145/bbat-0.1.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('33d3fedb5711a92d859884d625bc4c3256f2dcb05962679132e0fbe841345145')
source_aarch64=("bbat-0.1.0-linux-arm64.tar.gz::https://anoma.ly/release/bbat/files/a0acce2d5bdf47d43dec8530bdb6782a680fed05bcb2aef74381488e9bc6e699/bbat-0.1.0-linux-arm64.tar.gz")
sha256sums_aarch64=('a0acce2d5bdf47d43dec8530bdb6782a680fed05bcb2aef74381488e9bc6e699')

package() {
  install -Dm755 "$srcdir/bbat" "$pkgdir/usr/bin/bbat"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
