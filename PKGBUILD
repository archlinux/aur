# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=glint-viewer
pkgver=1.2.0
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
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('7273209ed4b8ee3f57c306a4d4ea5c10bcad25d1f8d80ada6345359e4b03eb4d')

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
