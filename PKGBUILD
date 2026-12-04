# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>

pkgname=owlshot-git
_pkgname=owlshot
pkgver=0.5.0.r2.g8605d02
pkgrel=1
pkgdesc='Wayland screenshot picker for mango and niri: freeze every output, pick a region, window or monitor, then save, copy or annotate (git main)'
arch=(x86_64 aarch64)
url='https://somegit.dev/Owlibou/owlshot'
license=(GPL-3.0-or-later MIT)
depends=(gcc-libs glibc libxkbcommon wl-clipboard)
# owlshot and owlkit declare rust-version 1.100, newer than Arch's rust; build
# with rustup's stable toolchain.
makedepends=(git rustup python)
# The text tests need a font; the theme font may not be installed.
checkdepends=(ttf-dejavu)
optdepends=('mangowm: window snapping and the window list through mmsg'
            'niri: window snapping and the window list through niri msg'
            'satty: the Annotate action'
            'libnotify: a notification after each action'
            'glib2: follow the gsettings color-scheme (neon/aeon)'
            'otf-geist-mono-nerd: the font the design is drawn in')
provides=("$_pkgname")
conflicts=("$_pkgname")
# owlkit comes in through Cargo (a git dependency pinned by tag), fetched in
# prepare().
source=("$_pkgname::git+https://somegit.dev/Owlibou/owlshot.git")
b2sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
  # The notices of the crates the binary links (tools/third_party.py).
  CARGO_NET_OFFLINE=true python tools/third_party.py -o target/THIRD-PARTY-NOTICES.txt
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/owlshot "$pkgdir/usr/bin/owlshot"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 LICENSES/Apex-MIT.txt "$pkgdir/usr/share/licenses/$pkgname/Apex-MIT.txt"
  install -Dm644 target/THIRD-PARTY-NOTICES.txt "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
  install -Dm644 docs/DEVELOPMENT.md "$pkgdir/usr/share/doc/$_pkgname/DEVELOPMENT.md"
}
