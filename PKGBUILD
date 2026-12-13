# Maintainer: Anomaly <releases@anoma.ly>
pkgname=blood-tools-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="Switch everyday Unix tools to their Blood drop-ins with PATH shims"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('blood-tools')
conflicts=('blood-tools')
optdepends=('bawk-bin' 'bdu-bin' 'bfd-bin' 'bgrep-bin' 'bjq-bin')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("blood-tools-0.2.1-linux-x64-baseline.tar.gz::https://anoma.ly/release/blood-tools/files/fd009d68242757cd120d7213484f249a23ee31af8e2cc70420726a57bb40f950/blood-tools-0.2.1-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('fd009d68242757cd120d7213484f249a23ee31af8e2cc70420726a57bb40f950')
source_aarch64=("blood-tools-0.2.1-linux-arm64.tar.gz::https://anoma.ly/release/blood-tools/files/7c5657f6d34f8d52e94e6f2580775b5f2e51a12c33f7adac0303cd7130eacdd0/blood-tools-0.2.1-linux-arm64.tar.gz")
sha256sums_aarch64=('7c5657f6d34f8d52e94e6f2580775b5f2e51a12c33f7adac0303cd7130eacdd0')

package() {
  install -Dm755 "$srcdir/blood-tools" "$pkgdir/usr/bin/blood-tools"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
