# Maintainer: Max Roder <maxroder@mailbox.org>
# Contributor: grigio <https://github.com/grigio>

pkgname=kanshi-gtk4-git
_pkgname=kanshi-gtk4
pkgver=0.6.0.r0.gbaef8b4
pkgrel=1
pkgdesc="Arrange displays on Wayland and save the layout as a kanshi profile"
arch=('x86_64')
url="https://github.com/grigio/kanshi-gtk4"
license=('GPL-3.0-only')
depends=('cairo' 'glib2' 'glibc' 'gtk4' 'hicolor-icon-theme' 'libadwaita' 'libgcc')
makedepends=('git' 'cargo' 'pkgconf')
optdepends=('kanshi: persist layouts across reboot and hotplug'
            'cosmic-randr: real mirroring on COSMIC'
            'wlr-randr: debugging fallback backend (KANSHI_GTK4_BACKEND=wlr-randr)')
checkdepends=('desktop-file-utils' 'python')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  desktop-file-validate data/io.github.kanshi_gtk4.desktop
  # writes_backup_once_and_restores_bytes is racy: backups are named with a
  # one-second timestamp (src/kanshi/config.rs), so its two writes get two
  # backups whenever slow fsyncs push them across a second boundary.
  # The kanshi_* tests pick up the user's running kanshi daemon when its
  # /proc/<pid>/environ is unreadable (src/kanshi/ctl.rs), e.g. because
  # apparmor.d's makepkg profile denies ptrace read.
  cargo test --frozen -- \
    --skip kanshi::config::tests::writes_backup_once_and_restores_bytes \
    --skip kanshi_engine_applies_the_generated_profile_and_keeps_it \
    --skip kanshi_engine_turns_a_dark_head_on_before_reloading \
    --skip kanshi_reload_failure_restores_the_previous_config
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/kanshi-gtk4 "$pkgdir/usr/bin/kanshi-gtk4"
  install -Dm644 data/io.github.kanshi_gtk4.desktop \
    "$pkgdir/usr/share/applications/io.github.kanshi_gtk4.desktop"
  install -Dm644 data/icons/hicolor/scalable/apps/io.github.kanshi_gtk4.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.kanshi_gtk4.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
