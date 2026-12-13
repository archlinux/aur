# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bdu-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="Fast disk usage analyzer with streaming TUI written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bdu"
license=('MIT')
provides=('bdu')
conflicts=('bdu')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bdu-0.1.2-linux-x64-baseline.tar.gz::https://anoma.ly/release/bdu/files/3584958248c2a4d61c65a00290368b93af52f00f26263a0ecab7161d3b586ff3/bdu-0.1.2-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('3584958248c2a4d61c65a00290368b93af52f00f26263a0ecab7161d3b586ff3')
source_aarch64=("bdu-0.1.2-linux-arm64.tar.gz::https://anoma.ly/release/bdu/files/fa61ebb5d0a6a69c70f9fc0930821cbb99ec336b061316523f905c2bbcfc4cb1/bdu-0.1.2-linux-arm64.tar.gz")
sha256sums_aarch64=('fa61ebb5d0a6a69c70f9fc0930821cbb99ec336b061316523f905c2bbcfc4cb1')

package() {
  install -Dm755 "$srcdir/bdu" "$pkgdir/usr/bin/bdu"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
