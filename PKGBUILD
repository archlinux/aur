# Maintainer: Cube1ber <https://github.com/cube-one-ber>
# AUR package `gitx-git`: builds the latest master from GitHub.
# Publish with packaging/aur/publish.sh.
pkgname=gitx-git
_pkgname=gitx
pkgver=0.1.0.r26.g18508b1
pkgrel=1
pkgdesc='Visibility-domain VCS with native secrets, lock-free workspaces, stacked diffs, and GitHub-compatible Git colocation'
arch=('x86_64')
url='https://github.com/cube-one-ber/gitx'
license=('LicenseRef-Glassbox')
depends=('gcc-libs' 'glibc')
optdepends=('fuse3: mount lazy FUSE workspaces with gitx ws mount')
makedepends=('git' 'cargo' 'protobuf' 'pkgconf')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!lto')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  local base
  base=$(sed -n '/^\[workspace.package\]/,/^\[/s/^version = "\(.*\)"/\1/p' Cargo.toml)
  printf '%s.r%s.g%s' "$base" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release -p gitx-cli
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  target/release/gitx --version
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/gitx "$pkgdir/usr/bin/gitx"
  install -Dm644 assets/icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/gitx.png"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
