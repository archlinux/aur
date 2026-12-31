# Maintainer: SHORiN-KiWATA <fcl709@outlook.com>
_pkgname=simaur
pkgname=simaur-git
pkgver=0.1.0.r62.g19b84ab
pkgrel=1
pkgdesc='Installs packages from the AUR and the repositories, for scripts and by hand'
arch=('x86_64')
url='https://github.com/Shorin-Linux/simaur'
license=('MIT')
# What building takes besides, base-devel, is brought along when it's needed.
depends=('glibc' 'libgcc' 'pacman' 'git' 'curl' 'libarchive' 'coreutils' 'bash')
makedepends=('cargo' 'git' 'lld')
optdepends=('bubblewrap: builds packages in a sandbox'
            'sudo: installs packages as an ordinary user')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')
options=('!debug' '!lto')

pkgver() {
  cd "$_pkgname"
  printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml)" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  export RUSTFLAGS="-Clink-arg=-fuse-ld=lld -Clink-arg=-Wl,-z,relro,-z,now,-z,pack-relative-relocs,--icf=all"
  cargo build --frozen --release --target "$CARCH-unknown-linux-gnu"
}

package() {
  cd "$_pkgname"
  install -Dm755 "target/$CARCH-unknown-linux-gnu/release/simaur" -t "$pkgdir/usr/bin"
  install -Dm644 docs/*.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
