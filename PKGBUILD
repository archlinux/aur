# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bjq-bin
pkgver=0.1.2
pkgrel=1
pkgdesc="Streaming jq-compatible JSON processor written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bjq"
license=('MIT')
provides=('bjq')
conflicts=('bjq')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bjq-0.1.2-linux-x64-baseline.tar.gz::https://anoma.ly/release/bjq/files/20d6d71c8ceeabf250dbb4a508ef7efd6f6315ac42099fea71f4c82c1f0e35e8/bjq-0.1.2-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('20d6d71c8ceeabf250dbb4a508ef7efd6f6315ac42099fea71f4c82c1f0e35e8')
source_aarch64=("bjq-0.1.2-linux-arm64.tar.gz::https://anoma.ly/release/bjq/files/27865a29cc932edbf5f8b4791d7190de9bc5b0781dbd7b99c6d795a58f451ca5/bjq-0.1.2-linux-arm64.tar.gz")
sha256sums_aarch64=('27865a29cc932edbf5f8b4791d7190de9bc5b0781dbd7b99c6d795a58f451ca5')

package() {
  install -Dm755 "$srcdir/bjq" "$pkgdir/usr/bin/bjq"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
