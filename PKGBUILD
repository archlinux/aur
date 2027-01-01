# Maintainer: Anomaly <releases@anoma.ly>
pkgname=blood-sd-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Find-and-replace CLI with atomic in-place writes, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('blood-sd')
conflicts=('blood-sd')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("blood-sd-0.1.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/blood-sd/files/e9464ba36e2ac839a9f84e2ffbb0c0fd59380ec6968644ef5f4f1fe1547b6c5a/blood-sd-0.1.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('e9464ba36e2ac839a9f84e2ffbb0c0fd59380ec6968644ef5f4f1fe1547b6c5a')
source_aarch64=("blood-sd-0.1.0-linux-arm64.tar.gz::https://anoma.ly/release/blood-sd/files/36339e01578d8c3f58c5f4d59ce0930ecad64d82dc4e1448c8fba1fceec1b14f/blood-sd-0.1.0-linux-arm64.tar.gz")
sha256sums_aarch64=('36339e01578d8c3f58c5f4d59ce0930ecad64d82dc4e1448c8fba1fceec1b14f')

package() {
  install -Dm755 "$srcdir/blood-sd" "$pkgdir/usr/bin/blood-sd"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
