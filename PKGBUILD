# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bdiff-bin
pkgver=0.2.3
pkgrel=1
pkgdesc="Drop-in diff that writes and applies unified patches, in safe Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org/bdiff"
license=('MIT')
provides=('bdiff')
conflicts=('bdiff')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bdiff-0.2.3-linux-x64-baseline.tar.gz::https://anoma.ly/release/bdiff/files/6b31becdeb24bfbe01e07db2b17e50bd51c1e8a1a8bbcfad7e912bf2e41e80fe/bdiff-0.2.3-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('6b31becdeb24bfbe01e07db2b17e50bd51c1e8a1a8bbcfad7e912bf2e41e80fe')
source_aarch64=("bdiff-0.2.3-linux-arm64.tar.gz::https://anoma.ly/release/bdiff/files/c72429f13d7826539f5b428597c18eb4ad0193f5a4bc6e49175d41eb0e2aba53/bdiff-0.2.3-linux-arm64.tar.gz")
sha256sums_aarch64=('c72429f13d7826539f5b428597c18eb4ad0193f5a4bc6e49175d41eb0e2aba53')

package() {
  install -Dm755 "$srcdir/bdiff" "$pkgdir/usr/bin/bdiff"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
