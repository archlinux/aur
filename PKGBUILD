# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bgrep-bin
pkgver=0.1.9
pkgrel=1
pkgdesc="Drop-in ripgrep replacement written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bgrep"
license=('MIT')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bgrep-0.1.9-linux-x64-baseline.tar.gz::https://anoma.ly/release/bgrep/files/5978cab207bc2549862cc77b6cad35e3d65152338894b054bedbbc08f52f4802/bgrep-0.1.9-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('5978cab207bc2549862cc77b6cad35e3d65152338894b054bedbbc08f52f4802')
source_aarch64=("bgrep-0.1.9-linux-arm64.tar.gz::https://anoma.ly/release/bgrep/files/ed2705dd278fcbf027e82de9860c0a25935fba0586cabb504ddf240d2f95bea4/bgrep-0.1.9-linux-arm64.tar.gz")
sha256sums_aarch64=('ed2705dd278fcbf027e82de9860c0a25935fba0586cabb504ddf240d2f95bea4')

package() {
  install -Dm755 "$srcdir/bgrep" "$pkgdir/usr/bin/bgrep"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
