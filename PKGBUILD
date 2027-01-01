# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bjq-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="JSON query tool, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bjq"
license=('MIT')
provides=('bjq')
conflicts=('bjq')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bjq-0.1.3-linux-x64-baseline.tar.gz::https://anoma.ly/release/bjq/files/46d40b51ff72ffb68e0f575eaa76af953c8a58274384982fa1b61150f64c3101/bjq-0.1.3-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('46d40b51ff72ffb68e0f575eaa76af953c8a58274384982fa1b61150f64c3101')
source_aarch64=("bjq-0.1.3-linux-arm64.tar.gz::https://anoma.ly/release/bjq/files/0db822ab3f9343d5df3483c7886f085d900f8fbb9c1e9225f6e7c881c86af5f2/bjq-0.1.3-linux-arm64.tar.gz")
sha256sums_aarch64=('0db822ab3f9343d5df3483c7886f085d900f8fbb9c1e9225f6e7c881c86af5f2')

package() {
  install -Dm755 "$srcdir/bjq" "$pkgdir/usr/bin/bjq"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
