# Maintainer: smiley <smiley@archlinux.org>

pkgname=cosmic-ext-storage-git
pkgver=0.1.0.r67.g0ba27cc
pkgrel=1
pkgdesc='Storage utility for the COSMIC desktop (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/cosmic-ext-orbit/cosmic-ext-storage'
license=('GPL-3.0-only')
options=('!lto')
depends=(
  'btrfs-progs'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libxkbcommon'
  'udisks2'
)
optdepends=(
  'dosfstools: FAT support'
  'e2fsprogs: ext4 support'
  'exfatprogs: exFAT support'
  'lvm2: LVM support'
  'ntfs-3g: NTFS support'
  'rclone: cloud storage support'
  'xfsprogs: XFS support'
)
makedepends=(
  'cargo'
  'clang'
  'git'
  'just'
  'pkgconf'
)
provides=('cosmic-ext-storage')
conflicts=('cosmic-ext-storage')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  local _ver
  _ver=$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -n1)
  printf '%s.r%s.g%s' "$_ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  just release --frozen
}

package() {
  cd "$pkgname"
  install -Dm755 target/release/cosmic-ext-storage "$pkgdir/usr/bin/cosmic-ext-storage"
  install -Dm644 resources/app.desktop \
    "$pkgdir/usr/share/applications/com.cosmic.ext.Storage.desktop"
  install -Dm644 resources/app.metainfo.xml \
    "$pkgdir/usr/share/appdata/com.cosmic.ext.Storage.metainfo.xml"
  install -Dm644 resources/icons/hicolor/scalable/apps/com.cosmic.ext.Storage.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.cosmic.ext.Storage.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
