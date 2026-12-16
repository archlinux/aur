# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bcsv-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="CSV and TSV tool to count, select, filter and rewrite tables, in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bcsv"
license=('MIT')
provides=('bcsv')
conflicts=('bcsv')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bcsv-0.1.3-linux-x64-baseline.tar.gz::https://anoma.ly/release/bcsv/files/3476923fdf0811d6b7bddbf4cb36fbbd39c32fa3ed39ede7bf37ed7985dbf722/bcsv-0.1.3-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('3476923fdf0811d6b7bddbf4cb36fbbd39c32fa3ed39ede7bf37ed7985dbf722')
source_aarch64=("bcsv-0.1.3-linux-arm64.tar.gz::https://anoma.ly/release/bcsv/files/c2a8d0486c6102f3c6293af69810369d9e0a6783c7f0c6f99878be0037cbc36a/bcsv-0.1.3-linux-arm64.tar.gz")
sha256sums_aarch64=('c2a8d0486c6102f3c6293af69810369d9e0a6783c7f0c6f99878be0037cbc36a')

package() {
  install -Dm755 "$srcdir/bcsv" "$pkgdir/usr/bin/bcsv"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
