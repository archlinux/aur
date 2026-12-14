# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bdiff-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="Drop-in diff that writes and applies unified patches, in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bdiff"
license=('MIT')
provides=('bdiff')
conflicts=('bdiff')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bdiff-0.2.1-linux-x64-baseline.tar.gz::https://anoma.ly/release/bdiff/files/ac917546d88a8a05d84e72547a35b58ca2c4e5f31ccd71341152534d19b77e48/bdiff-0.2.1-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('ac917546d88a8a05d84e72547a35b58ca2c4e5f31ccd71341152534d19b77e48')
source_aarch64=("bdiff-0.2.1-linux-arm64.tar.gz::https://anoma.ly/release/bdiff/files/0f82d9c986bb320aaf5fa9804b960969626a0e26e63957a2b3e39dcb51abd0d2/bdiff-0.2.1-linux-arm64.tar.gz")
sha256sums_aarch64=('0f82d9c986bb320aaf5fa9804b960969626a0e26e63957a2b3e39dcb51abd0d2')

package() {
  install -Dm755 "$srcdir/bdiff" "$pkgdir/usr/bin/bdiff"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
