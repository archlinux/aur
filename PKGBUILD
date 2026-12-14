# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bcsv-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="CSV and TSV tool to count, select, filter and rewrite tables, in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bcsv"
license=('MIT')
provides=('bcsv')
conflicts=('bcsv')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bcsv-0.1.2-linux-x64-baseline.tar.gz::https://anoma.ly/release/bcsv/files/132eae8e94d100da25589763b5206d032232aa5812e6f6eebb977f1bf505bc2f/bcsv-0.1.2-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('132eae8e94d100da25589763b5206d032232aa5812e6f6eebb977f1bf505bc2f')
source_aarch64=("bcsv-0.1.2-linux-arm64.tar.gz::https://anoma.ly/release/bcsv/files/e2492001ffbc171673a618ec1a80ba1472044fe8fb11792022c673c29cda09aa/bcsv-0.1.2-linux-arm64.tar.gz")
sha256sums_aarch64=('e2492001ffbc171673a618ec1a80ba1472044fe8fb11792022c673c29cda09aa')

package() {
  install -Dm755 "$srcdir/bcsv" "$pkgdir/usr/bin/bcsv"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
