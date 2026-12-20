# Maintainer: Nico <niconotnicko at gmail dot com>

pkgname=yolocam-linux
pkgver=0.2.0
pkgrel=1
pkgdesc='Native controls, live preview and firmware updates for the YoloLiv YoloCam S3'
arch=('x86_64' 'aarch64')
url='https://github.com/rwfresh/yolocam-linux'
license=('GPL-3.0-or-later')
# The GUI loads its display libraries at runtime (dlopen), so namcap cannot
# detect them: X11 or Wayland, xkbcommon and EGL/OpenGL through libglvnd.
depends=(
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
)
makedepends=('cargo')
# makepkg's LTO compiles ring's C code to GCC bitcode that the Rust linker
# cannot resolve. Upstream's own Rust LTO (Cargo release profile) still applies.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b8722d58345d0af8093836170ce2c0a0becd33a4589b2df89362aa2fd7a5507e')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # Upstream strips in its release profile; leave that to makepkg so the
  # debug package keeps its symbols.
  export CARGO_PROFILE_RELEASE_STRIP=false
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export CARGO_PROFILE_RELEASE_STRIP=false
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" -t "$pkgdir/usr/bin/"
  install -Dm644 "packaging/$pkgname.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 "packaging/$pkgname.svg" -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"

  install -Dm644 README.md docs/* -t "$pkgdir/usr/share/doc/$pkgname/"

  # Upstream asks binary distributions to keep these notices.
  install -Dm644 NOTICE THIRD_PARTY_NOTICES.md -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 packaging/licenses/* -t "$pkgdir/usr/share/licenses/$pkgname/third-party/"
}
