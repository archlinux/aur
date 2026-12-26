# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=shutr-git
pkgver=1.2.0.r4.ge28ee89
pkgrel=1
pkgdesc='Fast screenshot tool for Hyprland'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/shutr'
license=('GPL-3.0-or-later')
depends=('glibc' 'hyprland' 'libgcc')
makedepends=('cargo' 'git')
provides=('shutr')
conflicts=('shutr')
# freezr has the code shared with pickr, confr the code for the config files,
# and utilr small things that all of them need. Cargo expects them next to shutr.
source=("shutr::git+$url.git"
        "freezr::git+${url%/*}/freezr.git"
        "confr::git+${url%/*}/confr.git"
        "utilr::git+${url%/*}/utilr.git")
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP')

pkgver() {
  cd shutr
  # Until the first tag: the number of commits.
  if git describe --match 'v*' >/dev/null 2>&1; then
    git describe --long --abbrev=7 --match 'v*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

prepare() {
  cd shutr
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd shutr
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd shutr
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd shutr
  install -Dm755 target/release/shutr "$pkgdir/usr/bin/shutr"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
