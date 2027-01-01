# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bcsv-bin
pkgver=0.1.4
pkgrel=1
pkgdesc="CSV and TSV tool to count, select, filter and rewrite tables, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('bcsv')
conflicts=('bcsv')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bcsv-0.1.4-linux-x64-baseline.tar.gz::https://anoma.ly/release/bcsv/files/4dac793292acf7b2ad14a048604a5392428cffd4200c9e35db797c50441f4854/bcsv-0.1.4-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('4dac793292acf7b2ad14a048604a5392428cffd4200c9e35db797c50441f4854')
source_aarch64=("bcsv-0.1.4-linux-arm64.tar.gz::https://anoma.ly/release/bcsv/files/f1940d0a0c7584158e37094ec94c309fb4e3fae73bbfa7e5f768669e8d6f29bc/bcsv-0.1.4-linux-arm64.tar.gz")
sha256sums_aarch64=('f1940d0a0c7584158e37094ec94c309fb4e3fae73bbfa7e5f768669e8d6f29bc')

package() {
  install -Dm755 "$srcdir/bcsv" "$pkgdir/usr/bin/bcsv"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
