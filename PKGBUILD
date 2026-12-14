# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bdiff-bin
pkgver=0.2.2
pkgrel=1
pkgdesc="Drop-in diff that writes and applies unified patches, in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bdiff"
license=('MIT')
provides=('bdiff')
conflicts=('bdiff')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bdiff-0.2.2-linux-x64-baseline.tar.gz::https://anoma.ly/release/bdiff/files/68c2ec8e8dd593e749b5639cdf010853b60a3c11fc1380a20a5df7c6bc879da4/bdiff-0.2.2-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('68c2ec8e8dd593e749b5639cdf010853b60a3c11fc1380a20a5df7c6bc879da4')
source_aarch64=("bdiff-0.2.2-linux-arm64.tar.gz::https://anoma.ly/release/bdiff/files/2b9e5dc46653bd660e4d96f2da485e1c5947f9b0bddb1790e6939a2c491b327d/bdiff-0.2.2-linux-arm64.tar.gz")
sha256sums_aarch64=('2b9e5dc46653bd660e4d96f2da485e1c5947f9b0bddb1790e6939a2c491b327d')

package() {
  install -Dm755 "$srcdir/bdiff" "$pkgdir/usr/bin/bdiff"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
