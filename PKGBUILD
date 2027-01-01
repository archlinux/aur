# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bwc-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Streaming line, word, byte, and character counter, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('bwc')
conflicts=('bwc')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bwc-0.1.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/bwc/files/b5a7e301dda310afa32bf07ce8f39401151adfb10beb596538207c45639cc6ba/bwc-0.1.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('b5a7e301dda310afa32bf07ce8f39401151adfb10beb596538207c45639cc6ba')
source_aarch64=("bwc-0.1.0-linux-arm64.tar.gz::https://anoma.ly/release/bwc/files/372d45c30588329d66a93c58c1dc697251a4ff277ebebbb73a0391ea73e4c5ab/bwc-0.1.0-linux-arm64.tar.gz")
sha256sums_aarch64=('372d45c30588329d66a93c58c1dc697251a4ff277ebebbb73a0391ea73e4c5ab')

package() {
  install -Dm755 "$srcdir/bwc" "$pkgdir/usr/bin/bwc"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
