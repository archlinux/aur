# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bdiff-bin
pkgver=0.2.4
pkgrel=1
pkgdesc="File comparison tool that writes and applies unified patches, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('bdiff')
conflicts=('bdiff')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bdiff-0.2.4-linux-x64-baseline.tar.gz::https://anoma.ly/release/bdiff/files/26d9bd7286a04fa7eb3ec1f2c4458e33f50bf6a577f42514fc86b2c8ab9fae82/bdiff-0.2.4-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('26d9bd7286a04fa7eb3ec1f2c4458e33f50bf6a577f42514fc86b2c8ab9fae82')
source_aarch64=("bdiff-0.2.4-linux-arm64.tar.gz::https://anoma.ly/release/bdiff/files/1bc97f25d0702f9d9ae86d597367c83d4f1db11867c740d01856ccce9abd6e5e/bdiff-0.2.4-linux-arm64.tar.gz")
sha256sums_aarch64=('1bc97f25d0702f9d9ae86d597367c83d4f1db11867c740d01856ccce9abd6e5e')

package() {
  install -Dm755 "$srcdir/bdiff" "$pkgdir/usr/bin/bdiff"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
