# Maintainer: Carlos Prieto Ortiz <prietus@live.com>

pkgname=clils-git
pkgver=0.1.0.r4.g08e7d5e
pkgrel=1
pkgdesc='Terminal file browser with thumbnails, mouse support and network locations'
url='https://github.com/prietus/clils'
arch=('x86_64' 'aarch64')
license=('BSD-3-Clause')
depends=('gcc-libs' 'glibc')
makedepends=('cargo' 'git')
optdepends=('ffmpeg: video thumbnails'
            'imagemagick: PDF, SVG and other thumbnails the built-in decoders do not handle'
            'libarchive: compress and extract (bsdtar)'
            'gvfs: network locations (sftp://, ftp://, dav://)'
            'gvfs-smb: smb:// network locations'
            'gvfs-nfs: nfs:// network locations'
            'xdg-utils: open files with the default application'
            'ripdrag: drag files out to other applications')
provides=('clils')
conflicts=('clils')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd $pkgname
  # No release tags yet: version from Cargo.toml plus the commit count and hash.
  printf '%s.r%s.g%s' \
    "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -n1)" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd $pkgname
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd $pkgname
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd $pkgname
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd $pkgname
  install -Dm755 target/release/clils -t "$pkgdir/usr/bin"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/clils"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
