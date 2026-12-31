# Maintainer: marang <1550038+marang@users.noreply.github.com>
# Release template: the AUR workflow replaces pkgver, pkgrel, _commit, source,
# and sha256sums from the approved immutable release tag before verification,
# build, and publication. Placeholders must never reach the AUR.
pkgname=herdr-previewd
pkgver=0.4.0
pkgrel=1
_commit=7e0fcae4aa294f8586b4c8c90ce935a32ba8e58b
pkgdesc="Decoupled Rust sidecar daemon for secure remote browser previews in Herdr"
arch=('x86_64' 'aarch64')
url="https://entire.com/et/marang/herdr-previewd"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
optdepends=(
  'tailscale: HTTPS exposure via tailscale serve'
  'bubblewrap: sandboxed stream browser isolation'
  'sway: optional preferred headless Wayland compositor for webcodecs-ws streams (embedded fallback built in)'
  'ffmpeg: video encoding for webcodecs-ws streams'
  'pipewire: isolated per-session Opus audio capture (--audio)'
  'wireplumber: session manager for isolated PipeWire audio capture (--audio)'
  'pipewire-pulse: PulseAudio compatibility socket for isolated audio capture (--audio)'
  'google-chrome: Chromium browser for stream backends'
  'ardia-bin: Ardia browser for stream backends'
)
provides=('herdr-previewd')
conflicts=('herdr-previewd-bin')
options=('!debug' '!lto')
source=("herdr-previewd-$pkgver.tar.gz::https://get.izoone.com/herdr-previewd/v$pkgver/herdr-previewd-7e0fcae4aa294f8586b4c8c90ce935a32ba8e58b.tar.gz")
sha256sums=('21c1abf9dca9190d242ca90322e1daa5a9bcb7cd8f02f2e8204a24afea7c0645')

prepare() {
  cd "herdr-previewd-7e0fcae4aa294f8586b4c8c90ce935a32ba8e58b"
  if [[ "${CARGO_NET_OFFLINE:-false}" != "true" ]]; then
    export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
  fi
}

build() {
  cd "herdr-previewd-7e0fcae4aa294f8586b4c8c90ce935a32ba8e58b"
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen --bin herdr-previewd
}

check() {
  cd "herdr-previewd-7e0fcae4aa294f8586b4c8c90ce935a32ba8e58b"
  export CARGO_TARGET_DIR=target
  cargo test --release --frozen --lib
}

package() {
  cd "herdr-previewd-7e0fcae4aa294f8586b4c8c90ce935a32ba8e58b"
  install -Dm755 target/release/herdr-previewd "$pkgdir/usr/bin/herdr-previewd"
  ln -s herdr-previewd "$pkgdir/usr/bin/herdr-preview"
  install -Dm644 systemd/herdr-previewd.socket "$pkgdir/usr/lib/systemd/user/herdr-previewd.socket"
  install -Dm644 packaging/systemd/herdr-previewd.service "$pkgdir/usr/lib/systemd/user/herdr-previewd.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 skills/herdr-preview/SKILL.md "$pkgdir/usr/share/doc/$pkgname/SKILL.md"
}
