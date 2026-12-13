# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bfd-bin
pkgver=0.1.4
pkgrel=1
pkgdesc="Drop-in parallel fd file finder written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bfd"
license=('MIT')
provides=('bfd')
conflicts=('bfd')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bfd-0.1.4-linux-x64-baseline.tar.gz::https://anoma.ly/release/bfd/files/f9b83b13cd319b34012509fdfa6c45577c85cfb5a29e2bee7b5b6f71c665f03f/bfd-0.1.4-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('f9b83b13cd319b34012509fdfa6c45577c85cfb5a29e2bee7b5b6f71c665f03f')
source_aarch64=("bfd-0.1.4-linux-arm64.tar.gz::https://anoma.ly/release/bfd/files/d1e79ee21b3b688f3da482494bac02703f32db28eccdb7659d7eb0bbb4fab410/bfd-0.1.4-linux-arm64.tar.gz")
sha256sums_aarch64=('d1e79ee21b3b688f3da482494bac02703f32db28eccdb7659d7eb0bbb4fab410')

package() {
  install -Dm755 "$srcdir/bfd" "$pkgdir/usr/bin/bfd"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
