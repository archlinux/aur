# Maintainer: Koen Hendriks <info@koenhendriks.nl>
#
# Builds Kanso from the latest commit on main; makepkg -si here installs it. The release workflow pins pkgver to the
# tagged release and publishes this file to the AUR unchanged otherwise.

pkgname=kanso-tui-git
pkgver=0.10.1.r0.g1f574d6
pkgrel=1
pkgdesc='Terminal cockpit for Jira, GitLab merge requests and Claude Code'
arch=('x86_64' 'aarch64')
url='https://github.com/koenhendriks/kanso'
license=('MIT')
depends=('dbus' 'gcc-libs' 'glibc')
makedepends=('cargo' 'git')
optdepends=(
  'claude-code: start Claude Code sessions for tickets and merge requests'
  'tmux: open Claude in a tmux window or split'
  'gnome-keyring: keep tokens in the system keyring'
)
provides=('kanso-tui')
conflicts=('kanso-tui')
# makepkg's LTO turns the bundled C libraries (oniguruma) into bitcode the
# Rust link cannot resolve.
options=('!lto')
source=("kanso::git+$url.git")
sha256sums=('SKIP')

# Releases are tagged vX.Y.Z; commits after a tag become X.Y.Z.r3.gabc1234, which sorts between releases. Before the
# first tag: the version in Cargo.toml, then the commit count and the commit.
pkgver() {
  cd kanso
  local described
  if described=$(git describe --long --tags --match 'v*' 2>/dev/null); then
    echo "$described" | sed 's/^v//; s/-\([0-9]*\)-g/.r\1.g/'
  else
    printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -n1)" \
      "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

prepare() {
  cd kanso
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd kanso
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd kanso
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen
}

package() {
  cd kanso
  install -Dm755 target/release/kanso "$pkgdir/usr/bin/kanso"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md config.example.toml -t "$pkgdir/usr/share/doc/kanso/"
}
