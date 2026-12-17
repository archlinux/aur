# Maintainer: mruiz42 <42258072+mruiz42 at users dot noreply dot github dot com>

pkgname=nvrlink-git
_pkgname=nvrlink
pkgver=0.6.0.r2.g6b3e16f
pkgrel=1
pkgdesc='Desktop client for Reolink-compatible NVRs: live view, playback and alerts (not affiliated with Reolink; development version)'
arch=('x86_64' 'aarch64')
url='https://github.com/mruiz42/nvrlink'
license=('AGPL-3.0-or-later')
depends=(
  'glibc' 'gcc-libs'
  'ffmpeg'                        # libavcodec, libavutil, libswscale (FFmpeg 9.x)
  'alsa-lib'                      # alert chime
  'libxkbcommon' 'wayland'        # windowing (loaded at runtime)
  'libx11' 'libxcursor' 'libxi'   # windowing on X11
  'vulkan-icd-loader' 'libglvnd'  # rendering (Vulkan, or OpenGL/EGL fallback)
)
makedepends=('git' 'cargo' 'clang' 'pkgconf')
optdepends=(
  'libva-mesa-driver: hardware decoding on AMD'
  'intel-media-driver: hardware decoding on Intel'
  'libva-nvidia-driver: hardware decoding on NVIDIA'
  'gnome-keyring: remember the password (any Secret Service provider works, e.g. KWallet)'
  'xdg-desktop-portal: the "Load model file…" dialog for AI labels (plus a backend, e.g. xdg-desktop-portal-gtk or -kde)'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
# !debug: the release profile already strips symbols. !lto: makepkg's lto option adds
# -flto=auto to CFLAGS, so ring's C code is built as GCC LTO bytecode, which rust-lld
# (Rust's default linker) can't read: the link fails with undefined ring_core_* symbols.
options=('!debug' '!lto')
source=("$_pkgname::git+$url.git"
        "$_pkgname.desktop")
sha256sums=('SKIP'
            'e3c3478a0862c9f40af647a234b7ce443e386082b2eb5ee4fc128b09d40df8f6')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 --match 'v*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p nvrlink
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release -p nvrlink
}

package() {
  cd "$_pkgname"
  install -Dm755 "target/release/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE.md "$pkgdir/usr/share/licenses/$pkgname/NOTICE.md"
  install -Dm644 -t "$pkgdir/usr/share/doc/$_pkgname" README.md CHANGELOG.md SECURITY.md
  install -Dm644 "$srcdir/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
  for s in 32 48 128 256; do
    install -Dm644 "assets/icon/$s.png" \
      "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/$_pkgname.png"
  done
}
