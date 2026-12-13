# Maintainer: Anomaly <releases@anoma.ly>
pkgname=blood-tools-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Switch everyday Unix tools to their Blood drop-ins with PATH shims"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('blood-tools')
conflicts=('blood-tools')
optdepends=('bawk-bin' 'bdu-bin' 'bfd-bin' 'bgrep-bin' 'bjq-bin')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("blood-tools-0.2.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/blood-tools/files/2ce3e890047957837c15ca7cd965a65f330fddacb7becd8f51519fa0f39046a7/blood-tools-0.2.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('2ce3e890047957837c15ca7cd965a65f330fddacb7becd8f51519fa0f39046a7')
source_aarch64=("blood-tools-0.2.0-linux-arm64.tar.gz::https://anoma.ly/release/blood-tools/files/439448fad20df1fcfd414c51735f48526e680f4e7554bdeeaf4c5c0deb5588c2/blood-tools-0.2.0-linux-arm64.tar.gz")
sha256sums_aarch64=('439448fad20df1fcfd414c51735f48526e680f4e7554bdeeaf4c5c0deb5588c2')

package() {
  install -Dm755 "$srcdir/blood-tools" "$pkgdir/usr/bin/blood-tools"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
