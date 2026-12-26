# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=markr
pkgver=1.2.0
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
_framrver=0.3.0
_confrver=0.2.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "framr-$_framrver.tar.gz::${url%/*}/framr/archive/v$_framrver.tar.gz"
        "confr-$_confrver.tar.gz::${url%/*}/confr/archive/v$_confrver.tar.gz")
sha256sums=('088831976e31782913f287f9ff2ef01ad921c9a470dd9ae679b99c8347ee669e'
            '069ccb2cb161db87bf7a7330281db8c1a03aa0a2816543f1428c46d8d8b4e0e2'
            '9063a4d020b9a69a0b60264034129c3002d453dd029cb733ee334966443113b6')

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
