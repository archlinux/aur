# Maintainer: marang <1550038+marang@users.noreply.github.com>
# Release template: the AUR workflow replaces pkgver, pkgrel, source_x86_64,
# and sha256sums_x86_64 from the approved immutable release tag before
# verification, build, and publication. Placeholders must never reach the AUR.
pkgname=herdr-previewd-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Decoupled Rust sidecar daemon for secure remote browser previews in Herdr (prebuilt binary)"
arch=('x86_64')
url="https://entire.com/et/marang/herdr-previewd"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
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
conflicts=('herdr-previewd')
options=('!debug' '!strip')
source_x86_64=("herdr-previewd-bin-$pkgver-x86_64.tar.gz::https://get.izoone.com/herdr-previewd/v$pkgver/herdr-previewd_${pkgver}_linux_x86_64.tar.gz")
sha256sums_x86_64=('3b43b90946a64d12b864ff044e805949b870dd630bcb89dd996219b3dfb30455')

package() {
  cd "herdr-previewd_${pkgver}_linux_x86_64"
  install -Dm755 herdr-previewd "$pkgdir/usr/bin/herdr-previewd"
  ln -s herdr-previewd "$pkgdir/usr/bin/herdr-preview"
  install -Dm644 systemd/herdr-previewd.socket "$pkgdir/usr/lib/systemd/user/herdr-previewd.socket"
  install -Dm644 systemd/herdr-previewd.service "$pkgdir/usr/lib/systemd/user/herdr-previewd.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 SKILL.md "$pkgdir/usr/share/doc/$pkgname/SKILL.md"
}
