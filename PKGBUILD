# Maintainer: Anomaly <releases@anoma.ly>
pkgname=btoml-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="TOML to JSON converter, checker and dotted-path query written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/btoml"
license=('MIT')
provides=('btoml')
conflicts=('btoml')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("btoml-0.2.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/btoml/files/da26c3b13b66c9d4bff9f9667f11cad18489ee724f52e8708160b70d959b56bf/btoml-0.2.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('da26c3b13b66c9d4bff9f9667f11cad18489ee724f52e8708160b70d959b56bf')
source_aarch64=("btoml-0.2.0-linux-arm64.tar.gz::https://anoma.ly/release/btoml/files/b1f1a83e1077be6a02ce507477d7ed874e26a96daf799732d40e4997d0a5199b/btoml-0.2.0-linux-arm64.tar.gz")
sha256sums_aarch64=('b1f1a83e1077be6a02ce507477d7ed874e26a96daf799732d40e4997d0a5199b')

package() {
  install -Dm755 "$srcdir/btoml" "$pkgdir/usr/bin/btoml"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
