# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bgrep-bin
pkgver=0.1.7
pkgrel=1
pkgdesc="Drop-in ripgrep replacement written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bgrep"
license=('MIT')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bgrep-0.1.7-linux-x64-baseline.tar.gz::https://anoma.ly/release/bgrep/files/1e47e72179196abf7af3e059bb47104dd3b5ba4ecb2186163418502eb667327a/bgrep-0.1.7-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('1e47e72179196abf7af3e059bb47104dd3b5ba4ecb2186163418502eb667327a')
source_aarch64=("bgrep-0.1.7-linux-arm64.tar.gz::https://anoma.ly/release/bgrep/files/f2407729f0ca6e494ab48eb5af4e07b35a09fe8fc46e4ffc7de1d285b2927562/bgrep-0.1.7-linux-arm64.tar.gz")
sha256sums_aarch64=('f2407729f0ca6e494ab48eb5af4e07b35a09fe8fc46e4ffc7de1d285b2927562')

package() {
  install -Dm755 "$srcdir/bgrep" "$pkgdir/usr/bin/bgrep"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
