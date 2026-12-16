# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bdu-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="Fast disk usage analyzer with streaming TUI written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bdu"
license=('MIT')
provides=('bdu')
conflicts=('bdu')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bdu-0.1.3-linux-x64-baseline.tar.gz::https://anoma.ly/release/bdu/files/e1b8500c011cbfaca25ff459d195ca801cfaa009d7b6b797e8b0c8443389e38b/bdu-0.1.3-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('e1b8500c011cbfaca25ff459d195ca801cfaa009d7b6b797e8b0c8443389e38b')
source_aarch64=("bdu-0.1.3-linux-arm64.tar.gz::https://anoma.ly/release/bdu/files/d0be544d5ee52f9c232b022215774ec83c603094146a78037a3f793f17754642/bdu-0.1.3-linux-arm64.tar.gz")
sha256sums_aarch64=('d0be544d5ee52f9c232b022215774ec83c603094146a78037a3f793f17754642')

package() {
  install -Dm755 "$srcdir/bdu" "$pkgdir/usr/bin/bdu"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
