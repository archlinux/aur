# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bgrep-bin
pkgver=0.1.10
pkgrel=1
pkgdesc="Recursive text search, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bgrep"
license=('MIT')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bgrep-0.1.10-linux-x64-baseline.tar.gz::https://anoma.ly/release/bgrep/files/e5c87917cd11b1752a6c39b9fd8eb9fde6b66d189ff7e292884d440cb9a72e91/bgrep-0.1.10-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('e5c87917cd11b1752a6c39b9fd8eb9fde6b66d189ff7e292884d440cb9a72e91')
source_aarch64=("bgrep-0.1.10-linux-arm64.tar.gz::https://anoma.ly/release/bgrep/files/9ab7c8fe4a8b04a9afde40ea20c7e4074b006b4010646295103f9df4644aa083/bgrep-0.1.10-linux-arm64.tar.gz")
sha256sums_aarch64=('9ab7c8fe4a8b04a9afde40ea20c7e4074b006b4010646295103f9df4644aa083')

package() {
  install -Dm755 "$srcdir/bgrep" "$pkgdir/usr/bin/bgrep"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
