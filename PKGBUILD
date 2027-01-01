# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bmd-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Markdown and GFM renderer for terminals and HTML5, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('bmd')
conflicts=('bmd')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bmd-0.1.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/bmd/files/ed236e2498e015be371955402225fcad744a9130c862f5d0f9c1e2a738da5d3a/bmd-0.1.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('ed236e2498e015be371955402225fcad744a9130c862f5d0f9c1e2a738da5d3a')
source_aarch64=("bmd-0.1.0-linux-arm64.tar.gz::https://anoma.ly/release/bmd/files/0b6f6af0b5fb9a59ddfd6506602b051837282dc9413a6587736156e3e936c4b1/bmd-0.1.0-linux-arm64.tar.gz")
sha256sums_aarch64=('0b6f6af0b5fb9a59ddfd6506602b051837282dc9413a6587736156e3e936c4b1')

package() {
  install -Dm755 "$srcdir/bmd" "$pkgdir/usr/bin/bmd"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
