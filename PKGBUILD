# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bfd-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="Drop-in parallel fd file finder written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bfd"
license=('MIT')
provides=('bfd')
conflicts=('bfd')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bfd-0.1.3-linux-x64-baseline.tar.gz::https://anoma.ly/release/bfd/files/4c1db8ffd17543889d70595ca51a3fa8edb5038327845c28458b9c5c3a826871/bfd-0.1.3-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('4c1db8ffd17543889d70595ca51a3fa8edb5038327845c28458b9c5c3a826871')
source_aarch64=("bfd-0.1.3-linux-arm64.tar.gz::https://anoma.ly/release/bfd/files/f8a55b24b739a086f0258277b21fa8ef70fd5b645bc2f13a261f1fa3b3da935c/bfd-0.1.3-linux-arm64.tar.gz")
sha256sums_aarch64=('f8a55b24b739a086f0258277b21fa8ef70fd5b645bc2f13a261f1fa3b3da935c')

package() {
  install -Dm755 "$srcdir/bfd" "$pkgdir/usr/bin/bfd"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
