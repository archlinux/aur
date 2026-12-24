# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
#
# Builds scale_tail from a tagged release's source tarball and installs the binary, its desktop
# entry, icon and AppStream metadata, and the uQ integration folder (uq/, inert without uQ).
# After editing, regenerate .SRCINFO: makepkg --printsrcinfo > .SRCINFO

pkgname=scale_tail
# For a release, CI's `aur` job (scripts/aur-files.sh) fills in pkgver and the tarball's sha256
# and writes .SRCINFO; copy that artifact to the AUR repository, and back here.
pkgver=0.8.4
pkgrel=1
pkgdesc='System-tray control centre for the Tailscale CLI'
arch=(x86_64 aarch64)
url='https://github.com/asafelobotomy/scale_tail'
license=(MIT)
depends=(tailscale gcc-libs glibc dbus hicolor-icon-theme iproute2)
makedepends=(cargo)
optdepends=('libnotify: notifications (notify-send)'
            'xdg-utils: open login and release pages in the browser'
            'wl-clipboard: copy IPs and names (Wayland)'
            'xclip: copy IPs and names (X11)'
            'zenity: pick files to send with Taildrop'
            'polkit: ask once for the admin password that lets you control Tailscale'
            'nftables: open kill switches for Tailscale while another VPN is on'
            'uq: Tailscale tile in uQ quick settings instead of the tray')
options=(!lto !debug)
install=scale_tail.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a53ba40e1e9367ec3de3907e38cf4cec27a2c8ffe28aac5d5feb77f1daa5adef')

conflicts+=('uq<0.3.41')  # uq-compat: from uQ's compat/family.toml

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  # Every release's tests passed in CI before it was tagged. Running them again while the
  # package installs only makes setup longer, and a test that needs a terminal or a
  # session can fail in a clean build. UQ_CHECK=1 runs them.
  [ -n "${UQ_CHECK:-}" ] || { msg2 'skipping tests (CI runs them; set UQ_CHECK=1 to run)'; return 0; }
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

# Install each <id>/ folder under $1 (if any) to $2/<id>/.
_install_uq_folders() {
  local d
  for d in "$1"/*/; do
    [[ -d $d ]] || continue
    install -Dm644 -t "$2/$(basename "$d")" "$d"*
  done
}

package() {
  cd "$pkgname-$pkgver"
  local appid=io.github.asafelobotomy.scale_tail
  install -Dm755 target/release/scale_tail "$pkgdir/usr/bin/scale_tail"
  install -Dm644 "packaging/$appid.desktop" "$pkgdir/usr/share/applications/$appid.desktop"
  install -Dm644 "packaging/$appid.metainfo.xml" "$pkgdir/usr/share/metainfo/$appid.metainfo.xml"
  install -Dm644 packaging/scale_tail.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/scale_tail.png"
  # The VPN guard (docs/vpn.md): a root service that runs whenever tailscaled runs.
  install -Dm644 packaging/systemd/scale_tail-vpn-guard.service "$pkgdir/usr/lib/systemd/system/scale_tail-vpn-guard.service"
  install -Dm644 packaging/systemd/tailscaled-scale_tail.conf \
    "$pkgdir/usr/lib/systemd/system/tailscaled.service.d/scale_tail-vpn-guard.conf"
  install -Dm644 docs/vpn.md "$pkgdir/usr/share/doc/$pkgname/vpn.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"

  # uQ integration (Phase 4 spec §2.6): widgets, settings pages and problem codes.
  _install_uq_folders uq/widgets "$pkgdir/usr/share/uq/shell/widgets"
  _install_uq_folders uq/pages "$pkgdir/usr/share/uq/settings/pages"
  install -Dm644 uq/diag/scale-tail.toml "$pkgdir/usr/share/uq/diag/scale-tail.toml"
}
