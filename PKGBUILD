# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=cc-manager-git
_pkgname=cc-manager
pkgver=0.2.0_r11_g7766eb9
pkgrel=1
pkgdesc='Terminal dashboard that runs all your Claude Code sessions in one terminal, hosted by tmux (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/TheElevatedOne/cc-manager'
license=('GPL-3.0-or-later')
depends=(
  'gcc-libs'
  'glibc'
  'tmux'
)
makedepends=('cargo' 'git')
optdepends=(
  'claude-code: the program whose sessions are managed, if not installed another way'
  'libnotify: desktop notifications'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
# ring (TLS for the usage request) does not link with makepkg's LTO flags.
options=('!lto')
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
  # One test starts a tmux server on a socket in the temporary directory.
  cargo test --frozen --workspace
}

package() {
  cd "$_pkgname"
  make PREFIX=/usr DESTDIR="$pkgdir" install
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
