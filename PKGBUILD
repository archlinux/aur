# Maintainer: Firstpick firstpick1992@proton.me
pkgname=unipack-git
pkgver=0.1.5.r0.gf14f7c5
pkgrel=1
pkgdesc="Unified terminal UI for pip, npm, bun, cargo, brew, apt, pacman, AUR, rpm, flatpak, and snap (git version)"
arch=('x86_64' 'aarch64')
url="https://github.com/firstp1ck/unipack"
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=(
  'python: pip support'
  'python-pip: pip packages'
  'nodejs: npm packages'
  'bun: Bun package manager'
  'rust: cargo / rustup-installed crates'
  'pacman: Arch official packages'
  'yay: AUR packages'
  'paru: AUR packages'
  'flatpak: Flatpak applications'
  'snapd: snap packages'
  'dpkg: Debian/Ubuntu style packages (apt)'
  'rpm: RPM-based distributions'
)
makedepends=('cargo' 'git')
conflicts=('unipack' 'unipack-bin')
provides=('unipack')
source=("unipack::git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/unipack" || exit 1
  git describe --tags --long --always \
    | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$srcdir/unipack" || exit 1
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/unipack" || exit 1

  unset CC CXX AR LD CFLAGS CXXFLAGS LDFLAGS CHOST

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

check() {
  cd "$srcdir/unipack" || exit 1
  unset CC CXX AR LD CFLAGS CXXFLAGS LDFLAGS CHOST
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --release --all-features -- --test-threads=1
}

package() {
  cd "$srcdir/unipack" || exit 1
  install -Dm755 "target/release/unipack" "$pkgdir/usr/bin/unipack"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
