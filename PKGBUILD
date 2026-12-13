# Maintainer: edombek <edombek@yandex.ru>

pkgname=shellrs
pkgver=0.1.23
pkgrel=1
pkgdesc="High-performance native SSH client in Rust, GPU-rendered with GPUI"
arch=('x86_64' 'aarch64')
url="https://github.com/since2006/shell-rs"
license=('GPL-3.0-only')
# Runtime libraries verified against the built binary (ldd): the font stack
# (fontdb/zed-font-kit) and TLS (rustls/aws-lc) are pure Rust, D-Bus is
# spoken over a socket, and the Vulkan loader is opened at runtime by wgpu.
# libxau/libxdmcp come in transitively with libxcb.
depends=('gcc-libs' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'vulkan-icd-loader' 'hicolor-icon-theme' 'xdg-utils')
# fontconfig/freetype2: the build scripts of yeslogic-fontconfig-sys and
# freetype-sys need their .pc files even though the final binary does not
# link them; libxcb/libxkbcommon*/: the -lxcb -lxkbcommon -lxkbcommon-x11
# link flags need the unversioned .so files at link time.
makedepends=('base-devel' 'rust' 'cmake' 'clang' 'pkgconf' 'vulkan-headers'
             'git' 'fontconfig' 'freetype2' 'libxcb' 'libxkbcommon'
             'libxkbcommon-x11')
optdepends=('gnome-keyring: store passwords in the system keyring (Secret Service)'
            'keepassxc: alternative Secret Service provider for the keyring')
source=("shell-rs-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2e3f2b3c49667e25119f0649b1c9076577b0cd7df68c48a5d165a0d0aa12653f')

build() {
  cd "$srcdir/shell-rs-$pkgver"
  # Arch's default CFLAGS/CXXFLAGS include -flto=auto. The C code compiled by
  # the build scripts (cc-rs and cmake: AWS-LC, SQLite, tree-sitter grammars)
  # would become GCC LTO IR objects, which the final rust-lld link cannot
  # resolve (undefined aws_lc_* symbols). A trailing -fno-lto wins over
  # -flto=auto and keeps the objects native.
  export CFLAGS="$CFLAGS -fno-lto"
  export CXXFLAGS="$CXXFLAGS -fno-lto"
  # SHELLRS_UPDATE_CHANNEL is intentionally unset: the built-in updater
  # stays off and pacman manages updates. The commit is stamped so bug
  # reports can say exactly what was built.
  export SHELLRS_COMMIT=30311dab68ca6ecd8212fc6d6784a2f80157a0fa
  cargo build --release --locked --bin shellrs
}

package() {
  cd "$srcdir/shell-rs-$pkgver"
  install -Dm755 target/release/shellrs -t "$pkgdir/usr/bin/"
  install -Dm644 packaging/linux/shellrs.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 assets/logo/shellrs.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
  install -Dm644 assets/logo/shellrs.png -t "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/"
}