# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bdu-bin
pkgver=0.1.4
pkgrel=1
pkgdesc="Interactive disk usage analyzer, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bdu"
license=('MIT')
provides=('bdu')
conflicts=('bdu')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bdu-0.1.4-linux-x64-baseline.tar.gz::https://anoma.ly/release/bdu/files/22cb3d358cc2a6fa406bfb2a4b34294ec3192a3e55b5f6e22a7b1a02dcafae43/bdu-0.1.4-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('22cb3d358cc2a6fa406bfb2a4b34294ec3192a3e55b5f6e22a7b1a02dcafae43')
source_aarch64=("bdu-0.1.4-linux-arm64.tar.gz::https://anoma.ly/release/bdu/files/ca6098e20c46495655a4c8edf1202333481e8a7192413ac720ec39c0046383f1/bdu-0.1.4-linux-arm64.tar.gz")
sha256sums_aarch64=('ca6098e20c46495655a4c8edf1202333481e8a7192413ac720ec39c0046383f1')

package() {
  install -Dm755 "$srcdir/bdu" "$pkgdir/usr/bin/bdu"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
