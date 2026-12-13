# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bdiff-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Drop-in diff that writes and applies unified patches, in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bdiff"
license=('MIT')
provides=('bdiff')
conflicts=('bdiff')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bdiff-0.2.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/bdiff/files/98d833b094bb1c62f885f78194411497a52322fe37584823ce704bd207edff35/bdiff-0.2.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('98d833b094bb1c62f885f78194411497a52322fe37584823ce704bd207edff35')
source_aarch64=("bdiff-0.2.0-linux-arm64.tar.gz::https://anoma.ly/release/bdiff/files/9cba321107c426c015de95f9b82049b3c1984aae74c1ebd43f9f3f90985188a6/bdiff-0.2.0-linux-arm64.tar.gz")
sha256sums_aarch64=('9cba321107c426c015de95f9b82049b3c1984aae74c1ebd43f9f3f90985188a6')

package() {
  install -Dm755 "$srcdir/bdiff" "$pkgdir/usr/bin/bdiff"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
