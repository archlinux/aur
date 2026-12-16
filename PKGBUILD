# Maintainer: Anomaly <releases@anoma.ly>
pkgname=bpm-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="Process list you can sort, filter, move through and signal, written in Blood"
arch=('x86_64' 'aarch64')
url="https://blood-lang.org"
license=('MIT')
provides=('bpm')
conflicts=('bpm')
depends=('glibc')
options=('!debug' '!strip')
source_x86_64=("bpm-0.1.3-linux-x64-baseline.tar.gz::https://anoma.ly/release/bpm/files/0934eaac3165b9eac36d7f78bfae26adb59c5ad3b613f762bdd8db3ce1aaecee/bpm-0.1.3-linux-x64-baseline.tar.gz")
sha256sums_x86_64=('0934eaac3165b9eac36d7f78bfae26adb59c5ad3b613f762bdd8db3ce1aaecee')
source_aarch64=("bpm-0.1.3-linux-arm64.tar.gz::https://anoma.ly/release/bpm/files/b153a4eb9371287263a4c8d56fd69fc1db444c1b2afdb6a6900d0ef8108c53d8/bpm-0.1.3-linux-arm64.tar.gz")
sha256sums_aarch64=('b153a4eb9371287263a4c8d56fd69fc1db444c1b2afdb6a6900d0ef8108c53d8')

package() {
  install -Dm755 "$srcdir/bpm" "$pkgdir/usr/bin/bpm"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  if [ -f "$srcdir/UNICODE-LICENSE.txt" ]; then
    install -Dm644 "$srcdir/UNICODE-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/UNICODE-LICENSE.txt"
  fi
}
