# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bcsv-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="CSV and TSV tool to count, select, filter and rewrite tables, in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bcsv"
license=('MIT')
provides=('bcsv')
conflicts=('bcsv')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bcsv-0.1.1-linux-x64-baseline.tar.gz::https://anoma.ly/release/bcsv/files/e84abfaa72b5d73bc4173fea1522be4a33637922115ea1810eb2e815ad8761ea/bcsv-0.1.1-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('e84abfaa72b5d73bc4173fea1522be4a33637922115ea1810eb2e815ad8761ea')
source_aarch64=("bcsv-0.1.1-linux-arm64.tar.gz::https://anoma.ly/release/bcsv/files/a2bb1ecb4a910eba3aee3a8e1d8c0a21762e73cb9f7dad6c9c6587a67c4e9a24/bcsv-0.1.1-linux-arm64.tar.gz")
sha256sums_aarch64=('a2bb1ecb4a910eba3aee3a8e1d8c0a21762e73cb9f7dad6c9c6587a67c4e9a24')

package() {
  install -Dm755 "$srcdir/bcsv" "$pkgdir/usr/bin/bcsv"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
