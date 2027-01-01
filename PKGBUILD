# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bsort-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="Numeric and text line sorting tool, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('bsort')
conflicts=('bsort')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bsort-0.1.2-linux-x64-baseline.tar.gz::https://anoma.ly/release/bsort/files/2c42601cc41bbaf497f66d3b2f04be9613118a40d5e736416227d15c6e7aaaa2/bsort-0.1.2-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('2c42601cc41bbaf497f66d3b2f04be9613118a40d5e736416227d15c6e7aaaa2')
source_aarch64=("bsort-0.1.2-linux-arm64.tar.gz::https://anoma.ly/release/bsort/files/d15f9a3c49a09a959a9508b1520a338b6dea139cd3c9a464bc9e32682f34dbfe/bsort-0.1.2-linux-arm64.tar.gz")
sha256sums_aarch64=('d15f9a3c49a09a959a9508b1520a338b6dea139cd3c9a464bc9e32682f34dbfe')

package() {
  install -Dm755 "$srcdir/bsort" "$pkgdir/usr/bin/bsort"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
