pkgname=sysnow-bin
pkgver=0.0.2
pkgrel=1
pkgdesc='Linux system information: distro, CPU, memory, swap, and disk usage'
arch=('x86_64' 'aarch64')
url='https://github.com/teplostanski/sysnow'
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=("sysnow=$pkgver")
conflicts=('sysnow')
options=('!strip' '!debug')
source=("LICENSE::https://raw.githubusercontent.com/teplostanski/sysnow/v0.0.2/LICENSE")
sha256sums=('5dbd5694a79b52d6a0fd6656bec493b8258324cfa32ecad613420bc30c2af999')
source_x86_64=("sysnow-linux-x64-glibc::${url}/releases/download/v0.0.2/sysnow-linux-x64-glibc")
sha256sums_x86_64=('25f14a65a8d79d6b9b22cba1a505351c4e0f8a698f627dd77fcf4bb2cf535d14')
source_aarch64=("sysnow-linux-arm64-glibc::${url}/releases/download/v0.0.2/sysnow-linux-arm64-glibc")
sha256sums_aarch64=('80f7c3cafe4b8aaa294b87c29ec3723ddf6815a7e65939550ff6b207b5db7380')
noextract=('sysnow-linux-x64-glibc' 'sysnow-linux-arm64-glibc')

package() {
  case "$CARCH" in
    x86_64) _binary=sysnow-linux-x64-glibc ;;
    aarch64) _binary=sysnow-linux-arm64-glibc ;;
  esac
  install -Dm755 "$srcdir/$_binary" "$pkgdir/usr/bin/sysnow"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
