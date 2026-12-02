# Maintainer: StayBlue

pkgname=lyra-rpc-git
pkgver=0.0.1.r2.gf470bc8
pkgrel=1
pkgdesc='Discord rich presence for the Lyra music server'
arch=('x86_64' 'aarch64')
url='https://github.com/lyra-org/lyra-rpc'
license=('LicenseRef-LYPL-1.0')
makedepends=('git' 'zig>=0.17.1' 'zig<0.18')
provides=('lyra-rpc')
conflicts=('lyra-rpc')
source=("lyra-rpc::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd lyra-rpc
  (
    set -o pipefail
    git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
      printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
}

build() {
  cd lyra-rpc
  DESTDIR=build ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build \
    --summary all \
    --prefix /usr \
    --release=safe \
    -Dcpu=baseline \
    -Dpie
}

check() {
  cd lyra-rpc
  ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build test \
    --summary all \
    --release=safe \
    -Dcpu=baseline
}

package() {
  cd lyra-rpc
  cp -a build/. "$pkgdir/"
  install -Dm644 dist/systemd/lyra-rpc.service -t "$pkgdir/usr/lib/systemd/user/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
