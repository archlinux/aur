# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bfzf-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Non-interactive stdin-to-stdout fuzzy line filter, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('bfzf')
conflicts=('bfzf')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bfzf-0.1.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/bfzf/files/2379bfde88e86cf4870a21a3fc20ddc8019cb24b17d67cc044bcbbb58f513e71/bfzf-0.1.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('2379bfde88e86cf4870a21a3fc20ddc8019cb24b17d67cc044bcbbb58f513e71')
source_aarch64=("bfzf-0.1.0-linux-arm64.tar.gz::https://anoma.ly/release/bfzf/files/dbdf36995f04a0e99baf33644876a9915a3a4768ac8466447615505b2b592141/bfzf-0.1.0-linux-arm64.tar.gz")
sha256sums_aarch64=('dbdf36995f04a0e99baf33644876a9915a3a4768ac8466447615505b2b592141')

package() {
  install -Dm755 "$srcdir/bfzf" "$pkgdir/usr/bin/bfzf"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
