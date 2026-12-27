# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=cc-hw-git
_pkgname=cc-hw
pkgver=0.1.0_r2_g4e1527d
pkgrel=1
pkgdesc='Books RAM, CPU threads and GPU for the jobs of several Claude Code sessions on one computer (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/TheElevatedOne/claude-hw-sharing'
license=('GPL-3.0-or-later')
depends=(
  'glibc'
  'libgcc'
)
makedepends=('cargo' 'git')
optdepends=(
  'claude-code: the program whose sessions share the computer, if not installed another way'
  'nvidia-utils: GPU and VRAM use on NVIDIA cards'
  'systemd: RAM cap and measured RAM for every job (without it jobs are only booked)'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  set -o pipefail
  git describe --long --tags --abbrev=7 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/_/g' ||
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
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
  cargo build --frozen --release --workspace
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  # The unit tests only; the tests with real processes need a systemd user session.
  cargo test --frozen --workspace
}

package() {
  cd "$_pkgname"
  make PREFIX=/usr DESTDIR="$pkgdir" install
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
