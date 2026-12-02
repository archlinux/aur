# Maintainer: StayBlue

pkgname=lyra-rpc
pkgver=0.0.1
pkgrel=1
pkgdesc='Discord rich presence for the Lyra music server'
arch=('x86_64' 'aarch64')
url='https://github.com/lyra-org/lyra-rpc'
license=('LicenseRef-LYPL-1.0')
makedepends=('zig>=0.17.1' 'zig<0.18')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2d97ba484232b83811ff5e6e7e59748b4bf00ba15bfe12b26cc605940ff0dd53')

build() {
  cd "$pkgname-$pkgver"
  DESTDIR=build ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build \
    --summary all \
    --prefix /usr \
    --release=safe \
    -Dcpu=baseline \
    -Dpie
}

check() {
  cd "$pkgname-$pkgver"
  ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build test \
    --summary all \
    --release=safe \
    -Dcpu=baseline
}

package() {
  cd "$pkgname-$pkgver"
  cp -a build/. "$pkgdir/"
  install -Dm644 dist/systemd/lyra-rpc.service -t "$pkgdir/usr/lib/systemd/user/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
