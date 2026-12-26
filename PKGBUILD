# Maintainer: LukasVH <lukas.van.heddegem@proton.me>
pkgname=pickr-git
pkgver=0.3.0.r5.g3c78aca
pkgrel=1
pkgdesc='Fast color picker for Hyprland'
arch=('x86_64')
url='https://git.arch-box.net/LukasVH/pickr'
license=('GPL-3.0-or-later')
depends=('glibc' 'hyprland' 'libgcc')
makedepends=('cargo' 'git')
provides=('pickr')
conflicts=('pickr')
# freezr has the code shared with shutr, confr the code for the config files,
# and utilr small things that all of them need. Cargo expects them next to pickr.
source=("pickr::git+$url.git"
        "freezr::git+${url%/*}/freezr.git"
        "confr::git+${url%/*}/confr.git"
        "utilr::git+${url%/*}/utilr.git")
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP')

pkgver() {
  cd pickr
  # Until the first tag: the number of commits.
  if git describe --match 'v*' >/dev/null 2>&1; then
    git describe --long --abbrev=7 --match 'v*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

prepare() {
  cd pickr
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd pickr
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd pickr
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd pickr
  install -Dm755 target/release/pickr "$pkgdir/usr/bin/pickr"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
