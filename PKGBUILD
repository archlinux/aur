pkgname=sysnow-bin
pkgver=0.0.3
pkgrel=1
pkgdesc='Linux system information: distro, CPU, memory, swap, and disk usage'
arch=('x86_64' 'aarch64')
url='https://github.com/teplostanski/sysnow'
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=("sysnow=$pkgver")
conflicts=('sysnow')
options=('!strip' '!debug')
source=("LICENSE::https://raw.githubusercontent.com/teplostanski/sysnow/v0.0.3/LICENSE")
sha256sums=('5dbd5694a79b52d6a0fd6656bec493b8258324cfa32ecad613420bc30c2af999')
source_x86_64=("${url}/releases/download/v0.0.3/sysnow-linux-x64-glibc.tar.gz")
sha256sums_x86_64=('0e0f9a0fd1769d68e382afe998b38ab2f1dd122a785ba88b0ba1cec699ceb105')
source_aarch64=("${url}/releases/download/v0.0.3/sysnow-linux-arm64-glibc.tar.gz")
sha256sums_aarch64=('ed0de6a16e1f2647d652b3b03ce1340cd5b606f848d8bf21098058bd11385889')

package() {
  install -Dm755 "$srcdir/sysnow" "$pkgdir/usr/bin/sysnow"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
