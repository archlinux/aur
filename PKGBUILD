# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>

pkgname=owlnc-git
_pkgname=owlnc
pkgver=0.1.0.r1.g14a9105
pkgrel=1
pkgdesc='Wayland notification daemon: toasts, searchable history, a notification window, rules, chimes and an MCP server (git main)'
arch=(x86_64 aarch64)
url='https://somegit.dev/Owlibou/owlnc'
license=(GPL-3.0-or-later MIT)
depends=(gcc-libs glibc libxkbcommon sqlite)
# owlnc and owlkit declare rust-version 1.100, newer than Arch's rust; build
# with rustup's stable toolchain.
makedepends=(git rustup)
checkdepends=(ttf-dejavu)
optdepends=('pipewire: chimes (pw-play)'
            'otf-geist-mono-nerd: the font the design is drawn in'
            'chezmoi: let the window save settings into a chezmoi source')
provides=("$_pkgname")
conflicts=("$_pkgname")
# owlkit, the owl desktop's toolkit, is a path dependency (../owlkit), so its
# main is checked out beside owlnc's.
source=("$_pkgname::git+https://somegit.dev/Owlibou/owlnc.git"
        "owlkit::git+https://somegit.dev/Owlibou/owlkit.git")
b2sums=('SKIP'
        'SKIP')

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
  install -Dm755 target/release/owlnc "$pkgdir/usr/bin/owlnc"
  install -Dm644 contrib/owlnc.service "$pkgdir/usr/lib/systemd/user/owlnc.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 ../owlkit/LICENSES/Apex-MIT.txt "$pkgdir/usr/share/licenses/$pkgname/Apex-MIT.txt"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
  install -Dm644 docs/DESIGN.md "$pkgdir/usr/share/doc/$_pkgname/DESIGN.md"
}
