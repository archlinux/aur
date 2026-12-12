# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bpm-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Process list you can sort, filter, move through and signal, written in Blood"
arch=('x86_64')
url="https://blood-lang.org"
license=('MIT')
provides=('bpm')
conflicts=('bpm')
depends=('glibc')
options=('!debug')
source_x86_64=("bpm-0.1.1-linux-x64.tar.gz::https://anoma.ly/release/bpm/files/5dd7513a26b399280e65dddc6a681f5d6e2d453fc401c5723b5fb7c2749369a3/bpm-0.1.1-linux-x64.tar.gz")
sha256sums_x86_64=('5dd7513a26b399280e65dddc6a681f5d6e2d453fc401c5723b5fb7c2749369a3')

package() {
  install -Dm755 "$srcdir/bpm" "$pkgdir/usr/bin/bpm"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
