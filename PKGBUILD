# Maintainer: SHORiN-KiWATA <fcl709@outlook.com>
pkgname=chwd-arch-git
pkgver=1.25.0.r68.g2722df9
pkgrel=1
pkgdesc="CachyOS Hardware Detection Tool Forked for standard Arch Linux"
arch=(x86_64)
url="https://github.com/SHORiN-KiWATA/chwd"
license=(GPL-3.0-or-later)
depends=('glibc' 'libgcc' 'pciutils' 'lua' 'pacman' 'libusb')
makedepends=('git' 'cargo' 'clang')
provides=('chwd' 'chwd-db')
conflicts=('chwd' 'chwd-db')
# lld, the default linker of rust, cannot read the LTO objects that gcc makes from wrapper.c
options=(!debug !lto)
source=("${pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  git describe --long --tags 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/./g' ||
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/$pkgname"

  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"

  cd scripts/chwd-kernel
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$srcdir/$pkgname"

  export CARGO_TARGET_DIR="$PWD/target"

  # AUR helpers keep target/. Without this, package() may find the completions of an old version.
  cargo clean --release --frozen -p chwd
  cargo build --release --frozen

  cd scripts/chwd-kernel
  cargo build --release --frozen
}

check() {
  cd "$srcdir/$pkgname"

  export CARGO_TARGET_DIR="$PWD/target"
  cargo test --release --frozen
}

package() {
  cd "$srcdir/$pkgname"

  install -Dm755 "target/release/chwd" "$pkgdir/usr/bin/chwd"
  install -Dm755 scripts/chwd "$pkgdir"/var/lib/chwd/scripts/chwd
  install -Dm644 scripts/95-chwd-nvidia.hook "$pkgdir/usr/share/libalpm/hooks/95-chwd-nvidia.hook"
  install -Dm755 scripts/chwd-nvidia "$pkgdir/usr/share/libalpm/scripts/chwd-nvidia"

  local out_dir
  out_dir=$(dirname "$(find target/release/build -path '*/chwd*/out/chwd.bash' -print -quit)")
  install -Dm644 "$out_dir/chwd.bash" "$pkgdir/usr/share/bash-completion/completions/chwd"
  install -Dm644 "$out_dir/chwd.fish" "$pkgdir/usr/share/fish/vendor_completions.d/chwd.fish"
  install -Dm644 "$out_dir/_chwd" "$pkgdir/usr/share/zsh/site-functions/_chwd"

  install -d -m755 "$pkgdir"/var/lib/chwd/{db,local}/pci

  # install ids
  install -d -m755 "$pkgdir"/var/lib/chwd/ids
  cp -r ids/* "$pkgdir"/var/lib/chwd/ids

  cp -r profiles/pci "$pkgdir"/var/lib/chwd/db/
  cp -r profiles/usb "$pkgdir"/var/lib/chwd/db/

  install -Dm755 "target/release/chwd-kernel" "$pkgdir/usr/bin/chwd-kernel"
}

# vim:set sw=2 sts=2 et:
