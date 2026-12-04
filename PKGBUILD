# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>

pkgname=owlpolkit-git
_pkgname=owlpolkit
pkgver=0.1.0.r0.g31676b3
pkgrel=1
pkgdesc='Polkit authentication agent for the owl desktop: a layer-shell card whose dot row never shows the password length (git main)'
arch=(x86_64 aarch64)
url='https://somegit.dev/Owlibou/owlpolkit'
license=(GPL-3.0-or-later MIT)
depends=(gcc-libs glibc libxkbcommon polkit systemd-libs)
# owlpolkit and owlkit declare rust-version 1.100, newer than Arch's rust; build
# with rustup's stable toolchain.
makedepends=(git rustup)
checkdepends=(ttf-dejavu)
optdepends=('otf-geist-mono-nerd: the font the design is drawn in')
provides=("$_pkgname")
conflicts=("$_pkgname")
# owlkit comes in through Cargo (a git dependency pinned by tag), fetched in
# prepare().
source=("$_pkgname::git+https://somegit.dev/Owlibou/owlpolkit.git")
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
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/owlpolkit "$pkgdir/usr/bin/owlpolkit"
  install -Dm644 contrib/owlpolkit.service "$pkgdir/usr/lib/systemd/user/owlpolkit.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 LICENSES/Apex-MIT.txt "$pkgdir/usr/share/licenses/$pkgname/Apex-MIT.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
}
