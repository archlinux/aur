# Maintainer: Anomaly <releases@anoma.ly>
pkgname=btoml-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="TOML to JSON converter, checker and dotted-path query written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/btoml"
license=('MIT')
provides=('btoml')
conflicts=('btoml')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("btoml-0.1.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/btoml/files/ea880c221cf9f3b072aaafa27978b97cef2562201999af88ab0026b4d859bf2e/btoml-0.1.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('ea880c221cf9f3b072aaafa27978b97cef2562201999af88ab0026b4d859bf2e')
source_aarch64=("btoml-0.1.0-linux-arm64.tar.gz::https://anoma.ly/release/btoml/files/7703dd138ce90e5956df8de131abfb0908531f94f49d7a7006b8a88d23035c8a/btoml-0.1.0-linux-arm64.tar.gz")
sha256sums_aarch64=('7703dd138ce90e5956df8de131abfb0908531f94f49d7a7006b8a88d23035c8a')

package() {
  install -Dm755 "$srcdir/btoml" "$pkgdir/usr/bin/btoml"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
