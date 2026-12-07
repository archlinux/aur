# Maintainer: Josef Vybíhal <josef.vybihal@gmail.com>
pkgname=athas
pkgver=0.20.0
pkgrel=1
pkgdesc="A lightweight, cross-platform code editor, written in Rust and drawn by the GPU with GPUI, with Git support, AI agents, vim keybindings."
arch=('x86_64')
url="https://github.com/athasdev/athas"
license=('AGPL-3.0-or-later')
depends=(
    alsa-lib
    curl
    git
    glib2
    glibc
    libgcc
    libstdc++
    libxcb
    libx11
    libxkbcommon
    libxkbcommon-x11
    netcat
    sqlite
    vulkan-driver
    vulkan-icd-loader
    wayland
    fontconfig
    zstd
    webkit2gtk-4.1
    gtk3
)
makedepends=(
    cargo
    cargo-about
    clang
    cmake
    protobuf
    pkgconf
    vulkan-headers
    vulkan-validation-layers
    vulkan-utility-libraries
    libxi
    zlib
    dbus
    freetype2
    libglibutil
)
options=('strip' '!staticlibs' '!zipman' '!debug' 'buildflags' 'lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('12bbacff1928c443c624766c3e79dffa4cd39df77350472b8985f826afbbf56b')

_srcenv() {
	export CARGO_HOME="$srcdir"
	export CARGO_PROFILE_RELEASE_DEBUG=0
	export CARGO_PROFILE_RELEASE_STRIP=true
	export CARGO_PROFILE_RELEASE_LTO=thin
	export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
	export CARGO_PROFILE_RELEASE_OPT_LEVEL=3
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	CFLAGS+=' -ffat-lto-objects'
	CXXFLAGS+=' -ffat-lto-objects'
	RUSTFLAGS+=" --remap-path-prefix $PWD=/"
	export RELEASE_VERSION="$pkgver"
	export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
	export ZSTD_SYS_USE_PKG_CONFIG=1
	export OPENSSL_NO_VENDOR=1
}

prepare() {
  cd "$pkgname-$pkgver" && _srcenv
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname-$pkgver" && _srcenv
  export PROTOC=/usr/bin/protoc
  export PROTOC_INCLUDE=/usr/include
  cargo build --release --package athas --package cli
}

check() {
  cd "$pkgname-$pkgver" && _srcenv
  cargo test --frozen --package athas --package cli
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm0755 "target/release/$pkgname" -t "$pkgdir/usr/bin/"
  install -Dm0755 "target/release/$pkgname-cli" -t "$pkgdir/usr/bin/"
  install -Dm0644 packaging/icons/128x128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/athas.png"
  install -Dm0644 /dev/stdin "$pkgdir/usr/share/applications/athas.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Athas
Comment=A code editor
Exec=athas %F
Icon=athas
StartupWMClass=athas
Terminal=false
Categories=Utility;TextEditor;Development;
Keywords=Code;Editor;Text;Development;Programming;
EOF

}
