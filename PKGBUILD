# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=glint-viewer-git
pkgver=1.4.0.r2.g9547305
pkgrel=1
pkgdesc='Minimal, fast image viewer with SVG support'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/glint'
license=('GPL-3.0-or-later')
# Most of these are loaded at runtime, so ldd and namcap do not see them.
depends=('fontconfig' 'glibc' 'libgcc' 'libglvnd' 'libx11' 'libxcursor' 'libxi'
         'libxkbcommon' 'libxkbcommon-x11' 'wayland')
makedepends=('cargo' 'git')
checkdepends=('ttf-dejavu')
optdepends=('ttf-font: text in SVG images'
            'libheif: AVIF and HEIC images')
provides=('glint-viewer')
# The AUR package "glint" is another program that also installs /usr/bin/glint.
conflicts=('glint-viewer' 'glint')
# framr has the code shared with markr, confr the code for the config files,
# and utilr small things that all of them need. Cargo expects them next to glint.
source=("glint::git+$url.git"
        "framr::git+${url%/*}/framr.git"
        "confr::git+${url%/*}/confr.git"
        "utilr::git+${url%/*}/utilr.git")
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP')

pkgver() {
  cd glint
  git describe --long --abbrev=7 --match 'v*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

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
