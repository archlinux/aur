# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bfd-bin
pkgver=0.1.5
pkgrel=1
pkgdesc="Drop-in parallel fd file finder written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bfd"
license=('MIT')
provides=('bfd')
conflicts=('bfd')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bfd-0.1.5-linux-x64-baseline.tar.gz::https://anoma.ly/release/bfd/files/f53ac8f69e20baee2298f77331cf1f13ba5caaffb278b3732c4d122155bfc7bb/bfd-0.1.5-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('f53ac8f69e20baee2298f77331cf1f13ba5caaffb278b3732c4d122155bfc7bb')
source_aarch64=("bfd-0.1.5-linux-arm64.tar.gz::https://anoma.ly/release/bfd/files/99146f3c0df48f9dab98eb3eb916d80a097b4d121a2afd2196fccd64c022040d/bfd-0.1.5-linux-arm64.tar.gz")
sha256sums_aarch64=('99146f3c0df48f9dab98eb3eb916d80a097b4d121a2afd2196fccd64c022040d')

package() {
  install -Dm755 "$srcdir/bfd" "$pkgdir/usr/bin/bfd"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
