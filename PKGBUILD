# Maintainer: TheElevatedOne <adam.mlady@elevated.red>

pkgname=cc-multitool-git
_pkgname=cc-multitool
pkgver=0.2.0_r2_gcc89cbd
pkgrel=1
pkgdesc='Installer for a way to use Claude Code: preferences, hooks, skills and settings from a menu (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/TheElevatedOne/cc-multitool'
license=('GPL-3.0-or-later')
depends=(
  'glibc'
  'libgcc'
)
makedepends=('cargo' 'git')
optdepends=(
  'claude-code: the program that is set up, if not installed another way'
  'github-cli: for the preferences about GitHub'
  'libnotify: messages for the phone on the desktop too'
  'tmux: for CC Manager'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
# aws-lc (TLS for the downloads) does not link with makepkg's LTO flags.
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
  cargo test --frozen --workspace
}

package() {
  cd "$_pkgname"
  make PREFIX=/usr DESTDIR="$pkgdir" install
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
