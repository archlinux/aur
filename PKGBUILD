# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=glint-viewer
pkgver=1.2.1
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
# framr has the code shared with markr. Cargo expects it next to glint.
_framrver=0.1.0
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
        "framr-$_framrver.tar.gz::${url%/*}/framr/archive/v$_framrver.tar.gz")
sha256sums=('41491f598af0d77dcade2a615b6c25470209c80f5a2b28547059ba8e32e91a98'
            '8f88ae7bd2c0695675ce130aca77c883d0c1c71fe629bd68ca4b85c3375adf98')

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
