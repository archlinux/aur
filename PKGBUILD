# Maintainer: Dustin Pilgrim
# Author: Dustin Pilgrim

pkgname=stasis-git
pkgver=2.0.0beta.1.r1.ga3d4b81
pkgrel=1
pkgdesc="An idle manager for Wayland (git version)"
arch=('x86_64')
url="https://github.com/saltnpepper97/stasis"
license=('MIT')

depends=('glibc' 'libgcc' 'hicolor-icon-theme')
makedepends=('git' 'cargo')
optdepends=(
  'systemd: sleep and session locking via logind'
  'upower: battery and laptop lid'
  'pipewire: media and call detection via pw-dump'
  'libpulse: media and call detection via pactl (alternative to PipeWire)'
  'gzip: finding running Itch games'
)

provides=('stasis')
conflicts=('stasis')
options=('!debug' '!lto')

source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/stasis"
  # v2.0.0-beta.1-3-gabc1234 becomes 2.0.0beta.1.r3.gabc1234, which sorts before 2.0.0.
  git describe --long --tags | sed 's/^v//;s/-\([0-9]*\)-\(g[0-9a-f]*\)$/.r\1.\2/;s/-//g'
}

build() {
  cd "$srcdir/stasis"
  cargo build --release --locked
}

package() {
  cd "$srcdir/stasis"

  install -Dm755 "${CARGO_TARGET_DIR:-target}/release/stasis" "$pkgdir/usr/bin/stasis"
  install -Dm644 assets/stasis.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/stasis.png"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  install -Dm644 examples/stasis.kugi "$pkgdir/usr/share/doc/$pkgname/examples/stasis.kugi"
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" docs/*.md

  install -Dm644 docs/man/stasis.1 "$pkgdir/usr/share/man/man1/stasis.1"
  install -Dm644 docs/man/stasis.5 "$pkgdir/usr/share/man/man5/stasis.5"

  # The service in the repo points to ~/.local/bin.
  install -Dm644 packaging/stasis.service "$pkgdir/usr/lib/systemd/user/stasis.service"
  sed -i 's|%h/.local/bin/|/usr/bin/|' "$pkgdir/usr/lib/systemd/user/stasis.service"
}
