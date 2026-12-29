# Maintainer: Kolimi <ci@kolimi.local>
pkgname=kolimi-desktop
pkgver=0.8.3
pkgrel=1
pkgdesc="Kolimi desktop client: modern native Rust UI for self-hosted files and sync"
arch=('x86_64' 'aarch64')
url="https://github.com/chaitanyayeleti/kolimi"
license=('AGPL-3.0-or-later')
depends=('gtk4>=4.14')
makedepends=('rust' 'clang' 'pkgconf')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::https://github.com/chaitanyayeleti/kolimi/archive/refs/tags/desktop-v$pkgver.tar.gz")
sha256sums=('fbf03a7fe3a8ab952c89d5814511fada4409d20561f959d5dd6afe3bc3351526')
source_x86_64=("nsh-$pkgver-linux-x86_64.tar.gz::https://github.com/longbridge/nsh/releases/download/v0.11.1/nsh-linux-x86_64.tar.gz")
sha256sums_x86_64=('2458511b198e31e2c561a5ca4ac34bc84d0f4bcf3359eff6980d3c23385087b5')
source_aarch64=("nsh-$pkgver-linux-arm64.tar.gz::https://github.com/longbridge/nsh/releases/download/v0.11.1/nsh-linux-arm64.tar.gz")
sha256sums_aarch64=('e5e0d2682134d42f060d3e081e18db92f96632b795269995d5ddeb85867a2e23')

prepare() {
  mkdir -p nsh
  if [ "$CARCH" = "aarch64" ]; then
    tar -xzf "nsh-$pkgver-linux-arm64.tar.gz" -C nsh --strip-components=1
  else
    tar -xzf "nsh-$pkgver-linux-x86_64.tar.gz" -C nsh --strip-components=1
  fi
}

build() {
  cd "kolimi-desktop-v$pkgver/apps/kolimi-desktop"
  export RUSTUP_TOOLCHAIN=stable
  # aws-lc-sys (pulled in by rustls) requires -O0 for its jitterentropy RNG,
  # but Arch's hardened CFLAGS force -O2 afterwards, tripping a compile-time
  # #error. Disable the jitterentropy fallback so the OS RNG is used instead.
  export AWS_LC_SYS_NO_JITTER_ENTROPY=1
  # NSH's generated `runner` profile turns on fat LTO + one codegen unit,
  # which can push a single rustc process past 12 GiB and OOM modest hosts.
  # Keep the package build bounded: serialize crates and skip fat LTO.
  export CARGO_BUILD_JOBS=1
  export CARGO_PROFILE_RUNNER_LTO=off
  export CARGO_PROFILE_RUNNER_CODEGEN_UNITS=16
  "$srcdir/nsh/bin/nsh" package --target linux
}

package() {
  cd "kolimi-desktop-v$pkgver/apps/kolimi-desktop"
  local appdir="$pkgdir/usr/lib/dev.kolimi.desktop"
  install -d "$appdir" "$pkgdir/usr/bin" \
    "$pkgdir/usr/share/applications" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps" \
    "$pkgdir/usr/share/metainfo"
  cp -a .nsh/out/Kolimi/. "$appdir/"
  rm -f "$appdir/dev.kolimi.desktop.desktop" \
    "$appdir/dev.kolimi.desktop.png" \
    "$appdir/dev.kolimi.desktop.metainfo.xml"
  ln -s "../lib/dev.kolimi.desktop/Kolimi" "$pkgdir/usr/bin/Kolimi"
  ln -s "../lib/dev.kolimi.desktop/Kolimi" "$pkgdir/usr/bin/kolimi-desktop"
  install -Dm644 .nsh/out/Kolimi/dev.kolimi.desktop.desktop \
    "$pkgdir/usr/share/applications/dev.kolimi.desktop.desktop"
  install -Dm644 .nsh/out/Kolimi/dev.kolimi.desktop.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/dev.kolimi.desktop.png"
  install -Dm644 .nsh/out/Kolimi/dev.kolimi.desktop.metainfo.xml \
    "$pkgdir/usr/share/metainfo/dev.kolimi.desktop.metainfo.xml"
}
