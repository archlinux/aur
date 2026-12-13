# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bdu-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Fast disk usage analyzer with streaming TUI written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bdu"
license=('MIT')
provides=('bdu')
conflicts=('bdu')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bdu-0.1.1-linux-x64-baseline.tar.gz::https://anoma.ly/release/bdu/files/9d4875763887e141a9c507ea4c7f121a33640fefab545ee5d0d5ca8e0ecf5255/bdu-0.1.1-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('9d4875763887e141a9c507ea4c7f121a33640fefab545ee5d0d5ca8e0ecf5255')
source_aarch64=("bdu-0.1.1-linux-arm64.tar.gz::https://anoma.ly/release/bdu/files/49f96197631804b044d2c21aeb243f243c2e2559ff3d804d1b280da67b6d755f/bdu-0.1.1-linux-arm64.tar.gz")
sha256sums_aarch64=('49f96197631804b044d2c21aeb243f243c2e2559ff3d804d1b280da67b6d755f')

package() {
  install -Dm755 "$srcdir/bdu" "$pkgdir/usr/bin/bdu"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
