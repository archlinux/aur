# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=glint-viewer
pkgver=1.4.0
pkgrel=1
pkgdesc='Minimal, fast image viewer with SVG support'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/glint'
license=('GPL-3.0-or-later')
# Most of these are loaded at runtime, so ldd and namcap do not see them.
depends=('fontconfig' 'glibc' 'libgcc' 'libglvnd' 'libx11' 'libxcursor' 'libxi'
         'libxkbcommon' 'libxkbcommon-x11' 'wayland')
makedepends=('cargo')
checkdepends=('ttf-dejavu')
optdepends=('ttf-font: text in SVG images'
            'libheif: AVIF and HEIC images')
# The AUR package "glint" is another program that also installs /usr/bin/glint.
conflicts=('glint')
# framr has the code shared with markr, and confr the code for the config files.
# Cargo expects both next to glint.
_framrver=0.3.0
_confrver=0.2.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "framr-$_framrver.tar.gz::${url%/*}/framr/archive/v$_framrver.tar.gz"
        "confr-$_confrver.tar.gz::${url%/*}/confr/archive/v$_confrver.tar.gz")
sha256sums=('958e72017ac59a3b5fb34b3bb3976778c0d39051ae2be422b31afcfd32d0ea00'
            '069ccb2cb161db87bf7a7330281db8c1a03aa0a2816543f1428c46d8d8b4e0e2'
            '9063a4d020b9a69a0b60264034129c3002d453dd029cb733ee334966443113b6')

prepare() {
  cd glint
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd glint
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd glint
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  # The skipped test needs CJK, Hindi, Thai, Arabic and emoji fonts.
  cargo test --frozen -- --skip fallback_only_replaces_missing_chars
}

package() {
  cd glint
  install -Dm755 target/release/glint "$pkgdir/usr/bin/glint"
  install -Dm644 glint.desktop "$pkgdir/usr/share/applications/glint.desktop"
  install -Dm644 vendor/usvg/LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-usvg"
}
