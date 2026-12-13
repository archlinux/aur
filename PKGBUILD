# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bsort-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Drop-in POSIX and GNU sort written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bsort"
license=('MIT')
provides=('bsort')
conflicts=('bsort')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bsort-0.1.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/bsort/files/706bca3726cce1b29f6250c38d09aa23c4e67e6b43f7efa78861c2b386083476/bsort-0.1.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('706bca3726cce1b29f6250c38d09aa23c4e67e6b43f7efa78861c2b386083476')
source_aarch64=("bsort-0.1.0-linux-arm64.tar.gz::https://anoma.ly/release/bsort/files/607bc577ac202cb5ffc9a85c107afee7d2ebb3b9e8a2564514c2c08a68fe9ed7/bsort-0.1.0-linux-arm64.tar.gz")
sha256sums_aarch64=('607bc577ac202cb5ffc9a85c107afee7d2ebb3b9e8a2564514c2c08a68fe9ed7')

package() {
  install -Dm755 "$srcdir/bsort" "$pkgdir/usr/bin/bsort"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
