# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bbench-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="CLI and systems benchmarking tool with output parity gates, in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('bbench')
conflicts=('bbench')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bbench-0.1.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/bbench/files/1b6c6367ff5c2e842ad3930cab80486328fe54b40d0815dc7a86d6547086c95b/bbench-0.1.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('1b6c6367ff5c2e842ad3930cab80486328fe54b40d0815dc7a86d6547086c95b')
source_aarch64=("bbench-0.1.0-linux-arm64.tar.gz::https://anoma.ly/release/bbench/files/147b76d23cc734e6c49504a693e49de92da6840d427cbd7ea3a988c184755fc2/bbench-0.1.0-linux-arm64.tar.gz")
sha256sums_aarch64=('147b76d23cc734e6c49504a693e49de92da6840d427cbd7ea3a988c184755fc2')

package() {
  install -Dm755 "$srcdir/bbench" "$pkgdir/usr/bin/bbench"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
