# Maintainer: Anomaly <releases@anoma.ly>
pkgname=blood-loc-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Fast parallel code line counter, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('blood-loc')
conflicts=('blood-loc')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("blood-loc-0.1.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/blood-loc/files/81deef3fecc5b0fc7b1be2b17671e3f8b966546c2571bec058fab9747e9fbe2f/blood-loc-0.1.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('81deef3fecc5b0fc7b1be2b17671e3f8b966546c2571bec058fab9747e9fbe2f')
source_aarch64=("blood-loc-0.1.0-linux-arm64.tar.gz::https://anoma.ly/release/blood-loc/files/924ac1dfd5cb9f3c9d4f4773688d8edeb90b99ef896ebbae77438765ede87147/blood-loc-0.1.0-linux-arm64.tar.gz")
sha256sums_aarch64=('924ac1dfd5cb9f3c9d4f4773688d8edeb90b99ef896ebbae77438765ede87147')

package() {
  install -Dm755 "$srcdir/blood-loc" "$pkgdir/usr/bin/blood-loc"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
