# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bsed-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Stream editor for scripted text edits in the C locale, in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bsed-0.1.0-linux-x64-baseline.tar.gz::https://anoma.ly/release/bsed/files/73d267fad41e548fc797e638a8c3ba42705c245b698d84ebbf460b2b686442be/bsed-0.1.0-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('73d267fad41e548fc797e638a8c3ba42705c245b698d84ebbf460b2b686442be')
source_aarch64=("bsed-0.1.0-linux-arm64.tar.gz::https://anoma.ly/release/bsed/files/7f197ad783750d613c2878f6abeed07fcbf381aeb96e2b65b99e616c7cd84cde/bsed-0.1.0-linux-arm64.tar.gz")
sha256sums_aarch64=('7f197ad783750d613c2878f6abeed07fcbf381aeb96e2b65b99e616c7cd84cde')

package() {
  install -Dm755 "$srcdir/bsed" "$pkgdir/usr/bin/bsed"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
