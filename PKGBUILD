# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=markr
pkgver=1.1.0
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
# framr has the code shared with glint, and confr the code for the config files.
# Cargo expects both next to markr.
_framrver=0.2.0
_confrver=0.1.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "framr-$_framrver.tar.gz::${url%/*}/framr/archive/v$_framrver.tar.gz"
        "confr-$_confrver.tar.gz::${url%/*}/confr/archive/v$_confrver.tar.gz")
sha256sums=('ac7c6976406909e57851126237d13c9b2de72260670612bc59e54add7c1ff32b'
            '6498ac86fe0ddd65efae34b05f1ac39e36db6b37adb5b5e81530ae60e10218c8'
            '44c9aa5c1803fc9658b4e289839532a93507bffbccab87c1401ceb6c212c147d')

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
