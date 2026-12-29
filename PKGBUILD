# Maintainer: marang <1550038+marang@users.noreply.github.com>
# Release template: the AUR workflow replaces pkgver, pkgrel, _commit, source,
# and sha256sums from the approved immutable release tag before verification,
# build, and publication. Placeholders must never reach the AUR.
pkgname=herdr-previewd
pkgver=0.1.2
pkgrel=1
_commit=58ae162d8165c19266776f24616a70ab0a1a1061
pkgdesc="Decoupled Rust sidecar daemon for secure remote browser previews in Herdr"
arch=('x86_64' 'aarch64')
url="https://entire.com/et/marang/herdr-previewd"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
optdepends=(
  'tailscale: HTTPS exposure via tailscale serve'
  'bubblewrap: sandboxed stream browser isolation'
  'sway: headless Wayland compositor for webcodecs-ws streams'
  'ffmpeg: video encoding for webcodecs-ws streams'
  'google-chrome: Chromium browser for stream backends'
  'ardia-bin: Ardia browser for stream backends'
)
provides=('herdr-previewd')
conflicts=('herdr-previewd-bin')
options=('!debug' '!lto')
source=("herdr-previewd-$pkgver.tar.gz::https://get.izoone.com/herdr-previewd/v$pkgver/herdr-previewd-58ae162d8165c19266776f24616a70ab0a1a1061.tar.gz")
sha256sums=('13aeafd94112ccf9d0f82494815989dfb4e1bc2ee1f2886389d1fbe73287d0ba')

prepare() {
  cd "herdr-previewd-58ae162d8165c19266776f24616a70ab0a1a1061"
  if [[ "${CARGO_NET_OFFLINE:-false}" != "true" ]]; then
    export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
  fi
}

build() {
  cd "herdr-previewd-58ae162d8165c19266776f24616a70ab0a1a1061"
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen --bin herdr-previewd
}

check() {
  cd "herdr-previewd-58ae162d8165c19266776f24616a70ab0a1a1061"
  export CARGO_TARGET_DIR=target
  cargo test --release --frozen --lib
}

package() {
  cd "herdr-previewd-58ae162d8165c19266776f24616a70ab0a1a1061"
  install -Dm755 target/release/herdr-previewd "$pkgdir/usr/bin/herdr-previewd"
  ln -s herdr-previewd "$pkgdir/usr/bin/herdr-preview"
  install -Dm644 systemd/herdr-previewd.socket "$pkgdir/usr/lib/systemd/user/herdr-previewd.socket"
  install -Dm644 packaging/systemd/herdr-previewd.service "$pkgdir/usr/lib/systemd/user/herdr-previewd.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 skills/herdr-preview/SKILL.md "$pkgdir/usr/share/doc/$pkgname/SKILL.md"
}
