# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=markr
pkgver=1.0.0
pkgrel=1
pkgdesc='Fast screenshot annotation tool for Wayland'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/markr'
license=('GPL-3.0-or-later')
# Most of these are loaded at runtime, so ldd and namcap do not see them.
depends=('fontconfig' 'glibc' 'libgcc' 'libglvnd' 'libx11' 'libxcursor' 'libxi'
         'libxkbcommon' 'libxkbcommon-x11' 'ttf-font' 'wayland')
makedepends=('cargo')
checkdepends=('ttf-dejavu')
optdepends=('zenity: choose files'
            'kdialog: choose files, instead of zenity')
# framr has the code shared with glint. Cargo expects it next to markr.
_framrver=0.1.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "framr-$_framrver.tar.gz::${url%/*}/framr/archive/v$_framrver.tar.gz")
sha256sums=('e13a05c8cd9df146cda212d511ef0487a75c25a61f38f922bd377e3f0fbc1ee7'
            '8f88ae7bd2c0695675ce130aca77c883d0c1c71fe629bd68ca4b85c3375adf98')

prepare() {
  cd markr
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd markr
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd markr
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd markr
  install -Dm755 target/release/markr "$pkgdir/usr/bin/markr"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
