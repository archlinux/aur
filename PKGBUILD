# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bawk-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Awk interpreter, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bawk"
license=('MIT')
provides=('bawk')
conflicts=('bawk')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bawk-0.2.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/bawk/files/33fa1511df439dbde200cfcdb2ebb811fd362862dd00234c6f094c888d90c859/bawk-0.2.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('33fa1511df439dbde200cfcdb2ebb811fd362862dd00234c6f094c888d90c859')
source_aarch64=("bawk-0.2.0-linux-arm64.tar.gz::https://anoma.ly/release/bawk/files/17b84c396d558678a93fb6530f3c2c36af961973917dd29a9267b147007fb714/bawk-0.2.0-linux-arm64.tar.gz")
sha256sums_aarch64=('17b84c396d558678a93fb6530f3c2c36af961973917dd29a9267b147007fb714')

package() {
  install -Dm755 "$srcdir/bawk" "$pkgdir/usr/bin/bawk"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
