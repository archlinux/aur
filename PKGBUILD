# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bfd-bin
pkgver=0.1.6
pkgrel=1
pkgdesc="Parallel file search, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bfd"
license=('MIT')
provides=('bfd')
conflicts=('bfd')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bfd-0.1.6-linux-x64-baseline.tar.gz::https://anoma.ly/release/bfd/files/ff5e26a1985ce8c75f1486fa392978e481e316fb10a01494c9d77501f39c65e0/bfd-0.1.6-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('ff5e26a1985ce8c75f1486fa392978e481e316fb10a01494c9d77501f39c65e0')
source_aarch64=("bfd-0.1.6-linux-arm64.tar.gz::https://anoma.ly/release/bfd/files/5f386076457d0c47c3b88a1bcf5d56b49ecbf9155dda813f3af0ec4faccc0779/bfd-0.1.6-linux-arm64.tar.gz")
sha256sums_aarch64=('5f386076457d0c47c3b88a1bcf5d56b49ecbf9155dda813f3af0ec4faccc0779')

package() {
  install -Dm755 "$srcdir/bfd" "$pkgdir/usr/bin/bfd"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
  if [ -f "$srcdir/THIRD-PARTY-NOTICES.md" ]; then
    install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
  fi
}
