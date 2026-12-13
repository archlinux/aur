# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bdiff-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Drop-in diff that also writes and applies unified patches, written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bdiff"
license=('MIT')
provides=('bdiff')
conflicts=('bdiff')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bdiff-0.2.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/bdiff/files/58a7f78b483a36a9358cdb697a4ae4ecab1b3ba7ca80e8071f9d0dcda67b15ca/bdiff-0.2.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('58a7f78b483a36a9358cdb697a4ae4ecab1b3ba7ca80e8071f9d0dcda67b15ca')
source_aarch64=("bdiff-0.2.0-linux-arm64.tar.gz::https://anoma.ly/release/bdiff/files/b4309618af5c20266abca2b37e5045eea634f7690fe557e0df7044305641b024/bdiff-0.2.0-linux-arm64.tar.gz")
sha256sums_aarch64=('b4309618af5c20266abca2b37e5045eea634f7690fe557e0df7044305641b024')

package() {
  install -Dm755 "$srcdir/bdiff" "$pkgdir/usr/bin/bdiff"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
