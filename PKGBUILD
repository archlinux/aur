# Maintainer: Keon Cachia <keonfarrugia@gmail.com>
# Contributor: Zhijian Li(Upstream developer, has no public email)
pkgname=rill
pkgver=0.8.0
pkgrel=1
pkgdesc="A minimalist scrolling window manager for river"
arch=('x86_64')
_zigwlver=0.7.0
_trans_cver=2.0.2
_arover=0.0.0
_aro_commit=630d99ed60fe61ccabe721f1af60881f8b2adde3
_wl_protover=1.50
_xkbver=1.13.2
_zigdeps+=(
  wayland-$_zigwlver-lQa1kuP8AQD5dW7_o-VKLVD_QbqXe7Zob78r2su7Pyex.tar.gz::https://codeberg.org/ifreund/zig-wayland/archive/v$_zigwlver.tar.gz
  translate_c-$_trans_cver-Q_BUWvBNBwBgPKQJPblip6M7AHNK_IPNPmyv4rSIQMQc.tar.gz::https://codeberg.org/ziglang/translate-c/archive/$_trans_cver.tar.gz
  aro-$_arover-JSD1QvCRNwC2O1Jkop9TO6sXb1U1vhrH8FnYK1VdEMKn.tar.gz::https://codeberg.org/ziglang/arocc/archive/$_aro_commit.tar.gz
  N-V-__8AAOM9EQA8SyN285exZO9Ib8FLAhn4cDW7q55sCWMl.tar.gz::https://gitlab.freedesktop.org/wayland/wayland-protocols/-/archive/1.50/wayland-protocols-$wl_protover.tar.gz
  N-V-__8AAGh7bAAD9LH6Hh6HB6br9SDZmRBbRu-_1NNpQ4GL.tar.gz::https://github.com/xkbcommon/libxkbcommon/archive/refs/tags/xkbcommon-$_xkbver.tar.gz
)
url="https://codeberg.org/lzj15/rill"
license=('MIT')
depends=('wayland' 'river')
makedepends=('zig>=0.17.0' 'tar')

source=(
  # Checksums keep failing for the archive so this will do
  $pkgname-$pkgver::git+$url.git"#tag=${pkgver}"
  "${_zigdeps[@]}"
)
sha256sums=('154f24b11c489000c1f9bde8bb31882184ba95e16efb919847f12631e8ac8684'
            '6eb33184b52f4b8f834c90f539dfb2fc0ec7ce5931896fadb4c3eab720b8c9b8'
            '0055bf8e96089eccb2bd231798d26526b8c99bb0f8c387282f711507b64813c8'
            '0405d59ed5894cb549bc26ea484fa27c48df34d703b25a3cb878a50c299b2609'
            'd8d1bfe0e037fbf88ef16e83b1aec60014e42684258c0bc21e0c2c97aa317ebb'
            'acc4d5f7c3cbba5f9f8d08d8bdbeede84ecede46792f47929aa9321873385528')

noextract=("${_zigdeps[@]%%::*}")
# Zig doesn't really have something like Cargo where it can fetch
# offline. Zig build --fetch is the closest and it has problems with
# its hashes see https://codeberg.org/ziglang/zig/issues/37053

prepare() {
  for file in "${_zigdeps[@]%%::*}"; do
    mkdir -p "zig-packages/${file%%.tar.gz*}"
    tar -xzf "$file" -C "zig-packages/${file%%.tar.gz*}" --strip-components=1
  done
}

build() {
  cd "$srcdir/$pkgname-$pkgver"

  export ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-cache/global"
  rm -rf "$ZIG_GLOBAL_CACHE_DIR"

  DESTDIR="build" zig build \
    --summary all \
    --prefix /usr \
    --search-prefix /usr \
    --build-id=sha1 \
    -Dtarget=native-linux.6.6-gnu.2.40 \
    -Dcpu=baseline \
    -Doptimize=ReleaseSafe \
    -Dpie=true \
    --system $srcdir/zig-packages 
}


package() {
  cd "$srcdir/$pkgname-$pkgver"

  cp -a build/* "$pkgdir"

  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE
}

# vim:set ts=2 sw=2 et:
