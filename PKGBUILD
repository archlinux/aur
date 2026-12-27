# Maintainer: Nekomiko <nekomiko.moe at gmail dot com>
# SPDX-FileCopyrightText: Arch Linux contributors
# SPDX-License-Identifier: 0BSD

pkgbase=limine-bootsmith-git
pkgname=('limine-bootsmith-git' 'limine-bootsmith-hooks-git')
pkgver=0.6.0.r0.g30016a4
pkgrel=1
pkgdesc='Build initramfs images and keep the Limine boot menu in sync with installed kernels'
arch=('x86_64')
url='https://github.com/Nekumiko/limine-bootsmith'
license=('MIT AND GPL-2.0-only')
depends=('glibc' 'libgcc' 'pacman' 'util-linux')
# The Cargo manifest requires Rust 1.100.1 or later.
makedepends=('cargo' 'cmark' 'efibootmgr' 'git' 'python>=3.11')
optdepends=(
  'booster: build initramfs images with Booster'
  'cryptsetup: resolve encrypted root devices'
  'efibootmgr: register and prioritize Limine in UEFI firmware'
  'dracut: build initramfs images with dracut'
  'limine: deploy the EFI loader and enroll a configuration hash'
  'limine-bootsmith-hooks-git: install Limine first in UEFI boot order and update entries automatically'
  'mkinitcpio: build initramfs images with mkinitcpio'
  'sbsigntools: sign and verify EFI images'
  'systemd-ukify: build unified kernel images with ukify'
)

_source_dir=limine-bootsmith
_rust_target="$CARCH-unknown-linux-gnu"
source=("$_source_dir::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$_source_dir"
  git describe --tags --long --match 'v[0-9]*' | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/;s/-/./g'
}

prepare() {
  cd "$srcdir/$_source_dir"

  # Pacman reports the installed package name to NeedsTargets.
  sed -i 's/^Target = limine-bootsmith-hooks$/Target = limine-bootsmith-hooks-git/' \
    packaging/arch/96-limine-bootsmith-refresh.hook
  sed -i 's/== limine-bootsmith-hooks ]]/== limine-bootsmith-hooks-git ]]/' \
    packaging/arch/limine-bootsmith-hook

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$_rust_target"
}

build() {
  cd "$srcdir/$_source_dir"
  export RUSTUP_TOOLCHAIN=stable
  cargo build --frozen --release --bin "$_source_dir" \
    --target "$_rust_target" --target-dir "$srcdir/target"
  CARGO_NET_OFFLINE=true CARGO_TARGET_DIR="$srcdir/target" ./scripts/build-man "$srcdir/man"
}

_install_licenses() {
  local licensedir="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 LICENSE THIRD_PARTY_NOTICES.md -t "$licensedir"
  install -Dm644 LICENSES/GPL-2.0-only.txt -t "$licensedir/LICENSES"
}

package_limine-bootsmith-git() {
  provides=("limine-bootsmith=$pkgver")
  conflicts=('limine-bootsmith')

  cd "$srcdir/$_source_dir"
  install -Dm755 "$srcdir/target/$_rust_target/release/$_source_dir" "$pkgdir/usr/bin/$_source_dir"
  _install_licenses

  local docdir="$pkgdir/usr/share/doc/$pkgname"
  DESTDIR="$pkgdir" PREFIX=/usr ./scripts/install-man "$srcdir/man"
  install -Dm644 README.md CONTRIBUTING.md -t "$docdir"
  ln -s "../../licenses/$pkgname/LICENSE" "$docdir/LICENSE"
  ln -s "../../licenses/$pkgname/LICENSES" "$docdir/LICENSES"
  ln -s "../../licenses/$pkgname/THIRD_PARTY_NOTICES.md" "$docdir/THIRD_PARTY_NOTICES.md"
  install -Dm644 docs/*.md -t "$docdir/docs"
  install -Dm644 docs/assets/bootsmith.svg -t "$docdir/docs/assets"
  install -Dm644 crates/limine-config/README.md -t "$docdir/crates/limine-config"
  install -Dm644 man/README.md -t "$docdir/man"
  install -Dm644 packaging/arch/{README.md,settings.toml.example,*.hook,*.install} \
    -t "$docdir/packaging/arch"
  install -Dm755 packaging/arch/{limine-bootsmith-hook,limine-mkinitcpio-install,limine-update} \
    -t "$docdir/packaging/arch"
}

package_limine-bootsmith-hooks-git() {
  pkgdesc='Pacman hooks to rebuild initramfs images and update the Limine boot menu'
  depends=("limine-bootsmith-git=$pkgver-$pkgrel" 'bash' 'efibootmgr' 'initramfs' 'limine>=12')
  optdepends=('cachyos-recovery: CachyOS Recovery environment for snapshot rollback')
  provides=("limine-bootsmith-hooks=$pkgver")
  conflicts=('limine-bootsmith-hooks' 'limine-entry-tool' 'limine-booster')
  install=limine-bootsmith-hooks.install
  backup=('etc/pacman.d/hooks/90-mkinitcpio-install.hook')

  cd "$srcdir/$_source_dir"
  _install_licenses

  cd packaging/arch
  install -Dm755 limine-bootsmith-hook limine-mkinitcpio-install \
    -t "$pkgdir/usr/share/libalpm/scripts"
  install -Dm755 limine-update "$pkgdir/usr/bin/limine-update"
  install -Dm644 {60-limine-bootsmith-record-removals,95-limine-bootsmith-reconcile-removals,96-limine-bootsmith-refresh}.hook \
    -t "$pkgdir/usr/share/libalpm/hooks"

  local hookdir="$pkgdir/etc/pacman.d/hooks"
  install -Dm644 90-mkinitcpio-install.hook -t "$hookdir"

  # Bootsmith owns kernel image generation and removal for these generators.
  local hook
  for hook in 60-booster-remove 90-booster-install 60-dracut-remove 90-dracut-install 60-mkinitcpio-remove; do
    ln -s /dev/null "$hookdir/$hook.hook"
  done
}
