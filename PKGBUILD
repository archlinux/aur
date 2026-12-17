# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=ccr-resume
_pkgname=ccr
pkgver=0.2.12
pkgrel=1
# AUR base "ccr" is the unrelated netCDF Community Codec Repository (ships no
# /usr/bin/ccr), hence this pkgname; the binary keeps upstream's name.
pkgdesc="CLI Code Resume - TUI session picker across Claude Code, Codex, and Gemini CLI"
arch=('x86_64')
url="https://github.com/brevity1swos/ccr"
license=('MIT')
depends=('gcc-libs')
makedepends=('cargo')
# rusqlite builds sqlite3.c through the cc crate; with makepkg's stock lto
# option CFLAGS gains -flto and that object holds only .gnu.lto_* sections,
# leaving every sqlite3_* symbol undefined at the rust-lld link.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('5e2cc6769235a83cd7bd15b1c2900d0c1dd4c77b49cb9617589ce0898bca0541')

prepare() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  # v0.2.12 was tagged before the fixture isolation landed upstream (c1a7048):
  # the Gemini CLI test lists the real OpenCode store without CCR_OPENCODE_DIR
  # and fails wherever one exists. Idempotent, asserted, and to be dropped at
  # the first release that ships the override.
  local _fixture=tests/gemini_cli.rs
  if ! grep -q CCR_OPENCODE_DIR "$_fixture"; then
    sed -i 's|\(\.env("CCR_GEMINI_DIR", self\.root\.join("gemini"))\)|\1\n            .env("CCR_OPENCODE_DIR", self.root.join("no-opencode"))|' "$_fixture"
  fi
  grep -q CCR_OPENCODE_DIR "$_fixture" ||
    { echo 'error: the fixture isolation no longer applies' >&2; exit 1; }
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$_pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen --release
}

package() {
  cd "$_pkgname-$pkgver"
  install -Dm755 "target/release/ccr" "$pkgdir/usr/bin/ccr"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

latestver() {
  gh api --paginate repos/brevity1swos/ccr/tags --jq '.[].name' |
      sed -nE 's/^v([0-9]+(\.[0-9]+)*)$/\1/p' | sort -V | tail -1
}
