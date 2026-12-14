# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bsort-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Drop-in POSIX and GNU sort written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bsort"
license=('MIT')
provides=('bsort')
conflicts=('bsort')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bsort-0.1.1-linux-x64-baseline.tar.gz::https://anoma.ly/release/bsort/files/a180e03b5e528ca3e602b06e2888aee75a231f3144dee4a0ba9c67f97fb912ee/bsort-0.1.1-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('a180e03b5e528ca3e602b06e2888aee75a231f3144dee4a0ba9c67f97fb912ee')
source_aarch64=("bsort-0.1.1-linux-arm64.tar.gz::https://anoma.ly/release/bsort/files/58115fb672b7bfb74d6e9d9cf65f9708334b154669107de9a8645f3f6992ad6e/bsort-0.1.1-linux-arm64.tar.gz")
sha256sums_aarch64=('58115fb672b7bfb74d6e9d9cf65f9708334b154669107de9a8645f3f6992ad6e')

package() {
  install -Dm755 "$srcdir/bsort" "$pkgdir/usr/bin/bsort"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
