# Maintainer: lcd1232 <aur.jbn0js@lcd1232.com>

pkgname=sekhmetx-git
_pkgname=sekhmetx
pkgver=0.9.48.r1.g5e87cf1
pkgrel=1
pkgdesc='Fast native DICOM viewer (2D, MPR, 3D, study comparison), a Rust port of IsiX/Horos (git version)'
arch=('x86_64')
url='https://github.com/CosmicTaco22/SekhmetX'
license=('LGPL-3.0-only')
depends=(
  'dbus'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
)
makedepends=(
  'cargo'
  'cmake'
  'git'
  'nasm'
)
optdepends=(
  'xdg-desktop-portal: native file dialogs'
  'zenity: fallback file dialogs'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
# makepkg's -flto leaves GCC bytecode in the bundled C libraries (charls,
# openjpeg), which rust-lld cannot link; Cargo's thin LTO still applies
options=('!lto')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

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
  # Leave stripping to makepkg so the -debug package gets the symbols
  export CARGO_PROFILE_RELEASE_STRIP=false
  cargo build --frozen --release
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/sekhmetx "$pkgdir/usr/bin/sekhmetx"
  install -Dm644 packaging/linux/sekhmetx.desktop "$pkgdir/usr/share/applications/sekhmetx.desktop"
  install -Dm644 assets/icon/sekhmetx-256.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/sekhmetx.png"
  install -Dm644 assets/icon/sekhmetx.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/sekhmetx.svg"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE COPYING NOTICE
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md
}
