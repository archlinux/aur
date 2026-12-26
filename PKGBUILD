# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=markr-git
pkgver=1.2.0.r2.g3370b0e
pkgrel=1
pkgdesc='Fast screenshot annotation tool for Wayland'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/markr'
license=('GPL-3.0-or-later')
# Most of these are loaded at runtime, so ldd and namcap do not see them.
depends=('fontconfig' 'glibc' 'libgcc' 'libglvnd' 'libx11' 'libxcursor' 'libxi'
         'libxkbcommon' 'libxkbcommon-x11' 'ttf-font' 'wayland')
makedepends=('cargo' 'git')
checkdepends=('ttf-dejavu')
optdepends=('zenity: choose files'
            'kdialog: choose files, instead of zenity')
provides=('markr')
conflicts=('markr')
# framr has the code shared with glint, confr the code for the config files,
# and utilr small things that all of them need. Cargo expects them next to markr.
source=("markr::git+$url.git"
        "framr::git+${url%/*}/framr.git"
        "confr::git+${url%/*}/confr.git"
        "utilr::git+${url%/*}/utilr.git")
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP')

pkgver() {
  cd markr
  # Until the first tag: the number of commits.
  if git describe --match 'v*' >/dev/null 2>&1; then
    git describe --long --abbrev=7 --match 'v*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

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
