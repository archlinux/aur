# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bgrep-bin
pkgver=0.1.8
pkgrel=1
pkgdesc="Drop-in ripgrep replacement written in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bgrep"
license=('MIT')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bgrep-0.1.8-linux-x64-baseline.tar.gz::https://anoma.ly/release/bgrep/files/18e74a60bdf9741da05b5b43bcf073892340c6789654589c46ee88a8243d76db/bgrep-0.1.8-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('18e74a60bdf9741da05b5b43bcf073892340c6789654589c46ee88a8243d76db')
source_aarch64=("bgrep-0.1.8-linux-arm64.tar.gz::https://anoma.ly/release/bgrep/files/e4a9773ad887de859abb35ad0ce38fafc0c584dc84e7581c0f87bf1a1509d541/bgrep-0.1.8-linux-arm64.tar.gz")
sha256sums_aarch64=('e4a9773ad887de859abb35ad0ce38fafc0c584dc84e7581c0f87bf1a1509d541')

package() {
  install -Dm755 "$srcdir/bgrep" "$pkgdir/usr/bin/bgrep"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
