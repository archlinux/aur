# Maintainer: mruiz42 <42258072+mruiz42 at users dot noreply dot github dot com>

pkgname=tvtunerlink-git
_pkgname=tvtunerlink
pkgver=0.1.0.r1.g5114f73
pkgrel=1
pkgdesc='Watch live TV from an HDHomeRun network tuner (unofficial; not affiliated with SiliconDust; development version)'
arch=('x86_64' 'aarch64')
url='https://github.com/mruiz42/tvtunerlink'
license=('AGPL-3.0-or-later')
depends=(
  'glibc' 'gcc-libs'
  'ffmpeg'                        # Arch's FFmpeg 9.x (GPL-3.0 build; see NOTICE.md)
  'alsa-lib'                      # sound
  'libxkbcommon' 'wayland'        # windowing (loaded at runtime)
  'libx11' 'libxcursor' 'libxi'   # windowing on X11
  'vulkan-icd-loader' 'libglvnd'  # rendering (Vulkan, or OpenGL/EGL fallback)
)
makedepends=('git' 'cargo' 'clang' 'pkgconf')
optdepends=(
  'libva-mesa-driver: hardware video decoding on AMD'
  'intel-media-driver: hardware video decoding on Intel'
  'libva-nvidia-driver: hardware video decoding on NVIDIA'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!debug')  # release profile already strips symbols
source=("$_pkgname::git+$url.git"
        "$_pkgname.desktop")
sha256sums=('SKIP'
            '6230361cf6a64af7ee3ce1f0db21d152054e02b0494feb5290bd357182c32429')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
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
  cargo build --frozen --release -p tvtunerlink
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # Runs against the in-repo fake tuner; the clip-based video tests skip without clips.
  cargo test --frozen --release --workspace
}

package() {
  cd "$_pkgname"
  install -Dm755 "target/release/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE.md "$pkgdir/usr/share/licenses/$pkgname/NOTICE.md"
  install -Dm644 -t "$pkgdir/usr/share/doc/$_pkgname" README.md CHANGELOG.md
  install -Dm644 "$srcdir/$_pkgname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
}
