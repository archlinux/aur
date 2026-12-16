# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bawk-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="Fast POSIX awk written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bawk"
license=('MIT')
provides=('bawk')
conflicts=('bawk')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bawk-0.1.3-linux-x64-baseline.tar.gz::https://anoma.ly/release/bawk/files/86f0f145f60b89e52e1d0966df0d0439e5c5c9cbc2c9e2ad56c6351d865d8b3e/bawk-0.1.3-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('86f0f145f60b89e52e1d0966df0d0439e5c5c9cbc2c9e2ad56c6351d865d8b3e')
source_aarch64=("bawk-0.1.3-linux-arm64.tar.gz::https://anoma.ly/release/bawk/files/b20df5db23c656d6409e9eab7cb9ab3db809fa422fefafe131801a725b668d73/bawk-0.1.3-linux-arm64.tar.gz")
sha256sums_aarch64=('b20df5db23c656d6409e9eab7cb9ab3db809fa422fefafe131801a725b668d73')

package() {
  install -Dm755 "$srcdir/bawk" "$pkgdir/usr/bin/bawk"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
