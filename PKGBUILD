# Maintainer: Dustin Pilgrim <dustin.pilgrim1997@gmail.com>

pkgname=halley-git
_pkgname=halley
pkgver=r2196.27005ea
pkgrel=1
pkgdesc="Spatial Wayland compositor built around infinite workspace navigation"
arch=('x86_64')
url="https://github.com/saltnpepper97/halley"
license=('GPL-3.0-only')
depends=(
  'wayland'
  'libxkbcommon'
  'libinput'
  'seatd'
  'mesa'
  'libdrm'
)
makedepends=(
  'git'
  'rust'
  'cargo'
  'pkgconf'
)
optdepends=(
  'xdg-desktop-portal-halley: native ScreenCast/Screenshot portal backend'
  'xorg-xwayland: X11 application support'
  'xdg-desktop-portal-gtk: fallback backend for common file/dialog portals'
  'fuzzel: the default launcher'
  'ghostty: terminal for the default-terminal binding'
  'kitty: terminal for the default-terminal binding'
  'foot: terminal for the default-terminal binding'
  'wezterm: terminal for the default-terminal binding'
  'alacritty: terminal for the default-terminal binding'
  'wireplumber: provides wpctl for default media-key bindings'
)
options=('!debug' '!lto')
provides=('halley')
conflicts=('halley')
source=("git+https://github.com/saltnpepper97/halley.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$_pkgname"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$srcdir/$_pkgname"
  export CARGO_TARGET_DIR=target
  cargo build --release --locked -p halley -p halley-cli
}

check() {
  cd "$srcdir/$_pkgname"
  cargo test --release --locked -p halley-cli --no-fail-fast
}

package() {
  cd "$srcdir/$_pkgname"

  install -Dm755 "target/release/halley" \
    "$pkgdir/usr/bin/halley"

  install -Dm755 "target/release/halleyctl" \
    "$pkgdir/usr/bin/halleyctl"

  install -Dm755 "packaging/wayland-sessions/halley-session" \
    "$pkgdir/usr/bin/halley-session"

  install -Dm644 "packaging/wayland-sessions/halley.desktop" \
    "$pkgdir/usr/share/wayland-sessions/halley.desktop"

  install -Dm644 "packaging/systemd-user/halley.service" \
    "$pkgdir/usr/lib/systemd/user/halley.service"

  install -Dm644 "packaging/systemd-user/halley-direct-session.target" \
    "$pkgdir/usr/lib/systemd/user/halley-direct-session.target"

  install -Dm644 "packaging/systemd-user/halley-shutdown.target" \
    "$pkgdir/usr/lib/systemd/user/halley-shutdown.target"

  # Keep GUI portal activation inside the graphical session.
  for portal in xdg-desktop-portal xdg-desktop-portal-gtk; do
    install -Dm644 "packaging/systemd-user/$portal.service.d/halley-session.conf" \
      "$pkgdir/usr/lib/systemd/user/$portal.service.d/halley-session.conf"
  done

  for shell in bash zsh fish; do
    target/release/halleyctl completions "$shell" > "halleyctl.$shell"
  done
  install -Dm644 halleyctl.bash \
    "$pkgdir/usr/share/bash-completion/completions/halleyctl"
  install -Dm644 halleyctl.zsh \
    "$pkgdir/usr/share/zsh/site-functions/_halleyctl"
  install -Dm644 halleyctl.fish \
    "$pkgdir/usr/share/fish/vendor_completions.d/halleyctl.fish"

  install -Dm644 "LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
