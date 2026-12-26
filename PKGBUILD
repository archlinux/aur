# SPDX-License-Identifier: GPL-3.0-or-later
# Maintainer: Byeonghoon Yoo <bhyoo@bhyoo.com>

pkgname=subsync-studio
pkgver=0.1.1
pkgrel=1
pkgdesc='Desktop editor for adjusting subtitle timing against video'
arch=('x86_64')
url='https://github.com/isac322/subsync-studio'
license=('GPL-3.0-or-later')
depends=(
    'ffmpeg'
    'fontconfig'
    'glibc'
    'hicolor-icon-theme'
    'libgcc'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
    'mkvtoolnix-cli'
    'mpv'
    'vulkan-driver'
    'vulkan-icd-loader'
    'wayland'
    'xdg-desktop-portal'
)
makedepends=('cargo')
optdepends=('xdg-desktop-portal-gtk: File chooser on desktops without a file chooser portal')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")

prepare() {
    cd "$pkgname-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$pkgname-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    export CARGO_TARGET_DIR="$srcdir/target"
    export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/usr/src/$pkgname"
    export CFLAGS="${CFLAGS:-} -ffile-prefix-map=$srcdir=/usr/src/$pkgname"
    export RUSTUP_TOOLCHAIN=stable
    cargo build --frozen --release --bin "$pkgname"
}

package() {
    cd "$pkgname-$pkgver"
    DESTDIR="$pkgdir" PREFIX=/usr BINARY="$srcdir/target/release/$pkgname" bash scripts/install.sh
}

sha256sums=('079222f5881df1d44e6cae1678af21e309689813359c26b8e262a1b8d44f056f')
