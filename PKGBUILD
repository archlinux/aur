# Maintainer: Anomaly <releases@anoma.ly>
pkgname=blood-tools-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="PATH shims that switch everyday Unix tools to Blood versions"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('blood-tools')
conflicts=('blood-tools')
optdepends=('bawk-bin' 'bbat-bin' 'bbench-bin' 'bdiff-bin' 'bdu-bin' 'bfd-bin' 'bgrep-bin' 'bjq-bin' 'blood-sd-bin' 'bsed-bin' 'bsort-bin' 'bwc-bin')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("blood-tools-0.3.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/blood-tools/files/1594ae18a93a8dfa7a85f1c68cfea4b97658d6ac1fe381a708dd3e51bb02e4a6/blood-tools-0.3.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('1594ae18a93a8dfa7a85f1c68cfea4b97658d6ac1fe381a708dd3e51bb02e4a6')
source_aarch64=("blood-tools-0.3.0-linux-arm64.tar.gz::https://anoma.ly/release/blood-tools/files/f1d3e9574956decdcf2ae50086ae3d058d6763df4e776509a9cb3d5b84735f34/blood-tools-0.3.0-linux-arm64.tar.gz")
sha256sums_aarch64=('f1d3e9574956decdcf2ae50086ae3d058d6763df4e776509a9cb3d5b84735f34')

package() {
  install -Dm755 "$srcdir/blood-tools" "$pkgdir/usr/bin/blood-tools"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
