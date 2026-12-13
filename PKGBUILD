# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bcsv-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="CSV and TSV tool to count, select, filter and rewrite tables, in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bcsv"
license=('MIT')
provides=('bcsv')
conflicts=('bcsv')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bcsv-0.1.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/bcsv/files/5c5fefc243e1c4c0d7354156d112a6c5bd557298f85ece371b9172fc8c20158e/bcsv-0.1.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('5c5fefc243e1c4c0d7354156d112a6c5bd557298f85ece371b9172fc8c20158e')
source_aarch64=("bcsv-0.1.0-linux-arm64.tar.gz::https://anoma.ly/release/bcsv/files/2320cd5dda4328ecff8a3c553f98252b91c9625b18e48853d79b64e112116c16/bcsv-0.1.0-linux-arm64.tar.gz")
sha256sums_aarch64=('2320cd5dda4328ecff8a3c553f98252b91c9625b18e48853d79b64e112116c16')

package() {
  install -Dm755 "$srcdir/bcsv" "$pkgdir/usr/bin/bcsv"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
