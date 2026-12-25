# Maintainer: Juniper <trixelit.alias@gmail.com>

pkgname=rox-player
pkgver=2.2.0
pkgrel=1
pkgdesc="Fast, composable music player written in rust (foobar2000 for the current year)"
arch=('x86_64')
url="https://github.com/zealsprince/rox"
license=('AGPL-3.0-only')
depends=(
  'alsa-lib'
  'glibc'
  'gcc-libs'
  'sqlite'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
)
makedepends=('cargo' 'patch' 'curl' 'gcc' 'clang' 'cmake' 'libx11')
optdepends=(
  'vulkan-intel: Vulkan support for Intel graphics'
  'vulkan-radeon: Vulkan support for AMD graphics'
  'nvidia-utils: Vulkan support for Nvidia graphics'
  'noto-fonts-cjk: fast drawing of Japanese, Chinese and Korean text'
)
provides=('rox')
conflicts=('rox-player-git')
# makepkg's default -flto=auto turns the libprojectM archive into GCC LTO
# objects, and rustc links with lld, which can't read them: every projectm_*
# symbol comes back undefined at the final link.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('0a3510a61f0ef32eec769d27c4e6f27011635bd970c2e26bf7e2080be1162320')

prepare() {
  cd "rox-$pkgver"
  
  # Fetch and patch the GPUI crates for rox
  chmod +x scripts/vendor-gpui.sh
  ./scripts/vendor-gpui.sh

  # Fetch the pinned libprojectM that rox-milkdrop-sys builds with cmake
  chmod +x scripts/vendor-projectm.sh
  ./scripts/vendor-projectm.sh

  # Download rust deps
  export CARGO_HOME="$srcdir/cargo-home"
  cargo fetch --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "rox-$pkgver"
  export CARGO_HOME="$srcdir/cargo-home"

  # AUR build API keys from Upstream
  export LASTFM_API_KEY=186d4bf7bd5d686fedb15dc27f33b954
  export LASTFM_API_SECRET=56addddfc3e50143c90152568ce9185f
  export DISCORD_APPLICATION_ID=1531533372051030036
  export ACOUSTID_CLIENT_KEY=iWgPNqLgps

  # Tell ring and sqlite3-sys to link against system libraries / build C code correctly
  export LIBSQLITE3_SYS_USE_PKG_CONFIG=1

  # Fix ring's C/Assembly compilation
  export CC=gcc
  export CFLAGS="-O2 -fPIC"
  export RING_PREGEN_PREFIX=1

  export RUSTFLAGS="--remap-path-prefix=$srcdir=/"

  cargo build --offline --release --package rox --package rox-mcp
}

package() {
  cd "rox-$pkgver"
  
  # Install binary
  install -Dm755 "target/release/rox" "$pkgdir/usr/bin/rox"
  install -Dm755 "target/release/rox-mcp" "$pkgdir/usr/bin/rox-mcp"

  # Install Licence
  if [ -f "LICENSE" ]; then
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
  install -Dm644 "licenses/THIRD-PARTY.txt" "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY.txt"

  # Desktop entry & app icon
  install -Dm644 "crates/rox/assets/app/rox.desktop" "$pkgdir/usr/share/applications/rox.desktop"
  
  install -Dm644 "crates/rox/assets/app/rox.png" "$pkgdir/usr/share/pixmaps/rox.png"

  # File types: .roxw, .roxo, .roxp and .roxr open in rox
  install -Dm644 "crates/rox/assets/app/com.zealsprince.rox.xml" "$pkgdir/usr/share/mime/packages/com.zealsprince.rox.xml"
}
