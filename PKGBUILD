# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
#
# The AUR package: hauler built from a tagged release's source. The Packages
# workflow writes the published copy (version and checksum filled in, plus
# .SRCINFO) into its `aur` artifact; dist/arch/PKGBUILD builds from a
# checkout instead.

pkgname=hauler
pkgver=0.8.5
pkgrel=1
pkgdesc='Fast, resumable download manager: segmented engine, systemd daemon and Kirigami app'
arch=('x86_64')
url='https://github.com/asafelobotomy/hauler'
license=('GPL-3.0-or-later' 'MIT OR Apache-2.0')
depends=('libgcc' 'openssl' 'libstdc++' 'glibc' 'qt6-base' 'qt6-declarative'
         'kirigami' 'kitemmodels' 'qqc2-desktop-style')
makedepends=('cargo')
install=hauler.install
optdepends=('uq: Downloads widget in the bar, "Download with hauler" in look=see>do_ and the Downloads page in Settings'
            'libsecret: remember site logins in the keyring (secret-tool)'
            'polkit: add the browser extension when "From the browser" is switched on')
# Rust links its own LTO; makepkg's C/C++ LTO flags break the cxx-qt objects.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('59842695f8e057751f6b3868ba9212ffadae3bb147dbc2cf14675b0f9cea8418')

conflicts+=('oysterav<0.5.0' 'uq<0.3.41')  # uq-compat: from uQ's compat/family.toml

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --release --frozen -p hauler-cli -p hauler-daemon -p hauler-desktop
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 -t "$pkgdir/usr/bin" \
    target/release/hauler target/release/haulerd target/release/hauler-desktop
  install -Dm644 dist/systemd/hauler.socket "$pkgdir/usr/lib/systemd/user/hauler.socket"
  local unit
  for unit in hauler.service hauler-session.service; do
    sed 's|@BINDIR@|/usr/bin|' "dist/systemd/$unit" | install -Dm644 /dev/stdin "$pkgdir/usr/lib/systemd/user/$unit"
  done
  install -Dm644 dist/hauler.desktop "$pkgdir/usr/share/applications/hauler.desktop"
  install -Dm644 -t "$pkgdir/usr/share/metainfo" dist/io.github.asafelobotomy.hauler.metainfo.xml
  # uQ integration (uq/README.md): inert without uQ; the D-Bus service file
  # lets the session bus start haulerd through hauler-session.service.
  install -Dm644 -t "$pkgdir/usr/share/uq/shell/widgets/hauler" uq/widgets/hauler/widget.toml uq/widgets/hauler/Widget.qml
  install -Dm644 -t "$pkgdir/usr/share/uq/launcher" uq/launcher/hauler.provider
  install -Dm644 -t "$pkgdir/usr/share/uq/settings/pages/hauler" uq/pages/hauler/*
  install -Dm644 -t "$pkgdir/usr/share/uq/diag" uq/diag/hauler.toml
  install -Dm644 -t "$pkgdir/usr/share/dbus-1/services" uq/dbus/org.hauler.Hauler1.service
  # Browser extension (hauler browser install) and its native messaging helper.
  install -Dm644 -t "$pkgdir/usr/share/hauler/browser/chromium" browser/chromium/*
  install -Dm644 -t "$pkgdir/usr/share/hauler/browser/firefox" browser/firefox/*
  install -Dm755 dist/native-host "$pkgdir/usr/lib/hauler/native-host"
  # haulerd adds or takes out the extension when "From the browser" is switched (pkexec + polkit).
  install -Dm755 dist/browser-sync "$pkgdir/usr/lib/hauler/browser-sync"
  install -Dm644 -t "$pkgdir/usr/share/polkit-1/actions" dist/polkit/io.github.asafelobotomy.hauler.policy
  install -Dm644 -t "$pkgdir/usr/share/polkit-1/rules.d" dist/polkit/50-hauler-browser.rules
  install -Dm644 -t "$pkgdir/usr/share/libalpm/hooks" dist/alpm/hauler-browser.hook
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" COPYING LICENSE-MIT LICENSE-APACHE
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
