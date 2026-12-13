# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bjq-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Streaming jq-compatible JSON processor written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bjq"
license=('MIT')
provides=('bjq')
conflicts=('bjq')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bjq-0.1.1-linux-x64-baseline.tar.gz::https://anoma.ly/release/bjq/files/297a13bbde745e8641748737c7400282a1cd6998e93f7a2ffc32925571bae520/bjq-0.1.1-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('297a13bbde745e8641748737c7400282a1cd6998e93f7a2ffc32925571bae520')
source_aarch64=("bjq-0.1.1-linux-arm64.tar.gz::https://anoma.ly/release/bjq/files/dafdd0d39d5e096682cea2df058cc15fe16807b1e1dd5e530861427d77a1f573/bjq-0.1.1-linux-arm64.tar.gz")
sha256sums_aarch64=('dafdd0d39d5e096682cea2df058cc15fe16807b1e1dd5e530861427d77a1f573')

package() {
  install -Dm755 "$srcdir/bjq" "$pkgdir/usr/bin/bjq"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
