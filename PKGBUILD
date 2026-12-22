# Maintainer: Anomaly <releases@anoma.ly>
pkgname=blood-lang-bin
pkgver=0.0.19
pkgrel=1
pkgdesc="Self-hosting systems language written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('blood-lang')
conflicts=('blood-lang')
depends=('glibc')
optdepends=('clang: native code generation')
options=('!debug' '!strip')
source_x86_64=("blood-0.0.19-linux-x86_64.tar.gz::https://github.com/anomalyco/blood/releases/download/v0.0.19/blood-0.0.19-linux-x86_64.tar.gz")
sha256sums_x86_64=('1ed9c1a22f26a5de04901a0cd2ac4e5dc86fc74dc1151231d30cc01f88a1b9c8')
source_aarch64=("blood-0.0.19-linux-arm64.tar.gz::https://github.com/anomalyco/blood/releases/download/v0.0.19/blood-0.0.19-linux-arm64.tar.gz")
sha256sums_aarch64=('248d179c4d42c238a05ab8508b5de2c9ee32782290532274e8056393e46d1e90')

package() {
  install -dm755 "$pkgdir/usr/lib/blood"
  install -Dm755 "$srcdir/blood" "$pkgdir/usr/lib/blood/blood"
  install -Dm755 "$srcdir/blood-dev" "$pkgdir/usr/lib/blood/blood-dev"
  cp -a "$srcdir/std-store" "$pkgdir/usr/lib/blood/std-store"
  cp -a "$srcdir/share" "$pkgdir/usr/lib/blood/share"
  install -dm755 "$pkgdir/usr/bin"
  ln -s /usr/lib/blood/blood "$pkgdir/usr/bin/blood"
  ln -s /usr/lib/blood/blood-dev "$pkgdir/usr/bin/blood-dev"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  install -Dm644 "$srcdir/THIRD-PARTY-NOTICES.md" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.md"
}
