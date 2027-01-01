# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bpm-bin
pkgver=0.1.4
pkgrel=1
pkgdesc="Process list you can sort, filter, move through and signal, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('bpm')
conflicts=('bpm')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bpm-0.1.4-linux-x64-baseline.tar.gz::https://anoma.ly/release/bpm/files/badb7b3c5bda74bd84ba840132df7fe98262c313c445ab18798182cba7f37f87/bpm-0.1.4-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('badb7b3c5bda74bd84ba840132df7fe98262c313c445ab18798182cba7f37f87')
source_aarch64=("bpm-0.1.4-linux-arm64.tar.gz::https://anoma.ly/release/bpm/files/1eed0f75ae77ac40263f1bccf080285dc6341fa78d881e72d2b4c971e0b19811/bpm-0.1.4-linux-arm64.tar.gz")
sha256sums_aarch64=('1eed0f75ae77ac40263f1bccf080285dc6341fa78d881e72d2b4c971e0b19811')

package() {
  install -Dm755 "$srcdir/bpm" "$pkgdir/usr/bin/bpm"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
