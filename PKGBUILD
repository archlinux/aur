# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>

# Split package: scdr (MPL-2.0) and scx-uq (GPL-2.0, a sched_ext
# scheduler). Building scx-uq needs a running kernel with sched_ext.
pkgbase=scdr
pkgname=('scdr' 'scx-uq')
pkgver=0.10.0
pkgrel=1
pkgdesc="Process scheduling and priority daemon for EEVDF and sched_ext kernels"
arch=('x86_64' 'aarch64')
url="https://github.com/asafelobotomy/scdr"
license=('MPL-2.0')
makedepends=('cargo' 'clang' 'bpf' 'libbpf' 'libelf' 'zlib' 'dbus' 'systemd')
# The source archive the release workflow uploads (git archive of the tag),
# not GitHub's generated /archive/ tarball, whose bytes aren't guaranteed.
# The release's `aur` artifact has this PKGBUILD with the real checksum.
source=("$pkgbase-$pkgver.tar.gz::$url/releases/download/v$pkgver/$pkgbase-$pkgver.tar.gz")
sha256sums=('f49737928dcc9ddebafcd1b8026c0b383747c2f794498d177dc8225821903191')

conflicts+=('uq<0.3.41')  # uq-compat: from uQ's compat/family.toml

prepare() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
  make -C scx_uq BUILD="$srcdir/scx_uq" "$srcdir/scx_uq/scx_uq"
}

check() {
  # Every release's tests passed in CI before it was tagged. Running them again while the
  # package installs only makes setup longer, and a test that needs a terminal or a
  # session can fail in a clean build. UQ_CHECK=1 runs them.
  [ -n "${UQ_CHECK:-}" ] || { msg2 'skipping tests (CI runs them; set UQ_CHECK=1 to run)'; return 0; }
  cd "$pkgbase-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package_scdr() {
  install=scdr.install
  # scx-uq is scdr's own scheduler: scdr runs it on kernels with sched_ext.
  depends=('libgcc' 'glibc' 'dbus' 'systemd' 'scx-uq')
  optdepends=('pipewire: audio-client role (pw-dump)'
              'gamemode: game role'
              'power-profiles-daemon: per-power-profile roles'
              'uq: the Scheduling page and bar widget in uQ'
              'plasma-workspace: the SCDR panel widget in KDE Plasma'
              'kquickcharts: live graphs in the Plasma panel widget'
              'kcmutils: settings pages of the Plasma panel widget')

  cd "$pkgbase-$pkgver"
  ./packaging/install.sh "$pkgdir" target/release
}

package_scx-uq() {
  pkgdesc="scx_uQ, uQ's sched_ext scheduler: the focused app and short tasks first, builds wait"
  license=('GPL-2.0-only')
  install=scx-uq.install
  depends=('glibc' 'libbpf')
  optdepends=('scdr: runs it, switches its mode, and sends per-process and focus hints')
  # scx_devbox was its name in scdr 0.9.
  # No conflicts with scx-devbox (no shared files): both can sit side by side for one
  # transaction, so an AUR helper never stops at a conflict question. Bindle removes
  # the old package afterwards; scx-uq.install turns its boot unit off.
  replaces=('scx-devbox')

  cd "$pkgbase-$pkgver"
  make -C scx_uq BUILD="$srcdir/scx_uq" DESTDIR="$pkgdir" \
    PREFIX=/usr UNITDIR=/usr/lib/systemd/system install
}
