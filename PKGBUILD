# Maintainer: Anomaly <releases@anoma.ly>
pkgname=btoml-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="TOML checker, query tool and JSON converter, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('btoml')
conflicts=('btoml')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("btoml-0.2.1-linux-x64-baseline.tar.gz::https://anoma.ly/release/btoml/files/1c9eac2977b31d048f9d1c0c92c283f5fa650c00251d2e4aa1b373ae46db63e2/btoml-0.2.1-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('1c9eac2977b31d048f9d1c0c92c283f5fa650c00251d2e4aa1b373ae46db63e2')
source_aarch64=("btoml-0.2.1-linux-arm64.tar.gz::https://anoma.ly/release/btoml/files/a6d4bfa3b8bfa8b058d1ea80e7ef4a782b386c62209df5a6da2826bebefcd742/btoml-0.2.1-linux-arm64.tar.gz")
sha256sums_aarch64=('a6d4bfa3b8bfa8b058d1ea80e7ef4a782b386c62209df5a6da2826bebefcd742')

package() {
  install -Dm755 "$srcdir/btoml" "$pkgdir/usr/bin/btoml"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
