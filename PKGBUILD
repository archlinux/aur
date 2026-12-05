# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>

pkgname=owlbar-git
_pkgname=owlbar
pkgver=0.1.0.r195.g5c2f18e
pkgrel=1
pkgdesc='Wayland bar, popouts and on-screen display for mango and niri, drawn in the Apex holo language (git main)'
arch=(x86_64 aarch64)
url='https://somegit.dev/Owlibou/owlbar'
license=(GPL-3.0-or-later MIT Apache-2.0 LGPL-2.1-or-later)
depends=(gcc-libs glibc libxkbcommon)
# owlbar and owlkit declare rust-version 1.100, newer than Arch's rust; build
# with rustup's stable toolchain.
makedepends=(git rustup)
# The pixel tests draw text and look for the theme font, a symbol font and a
# fallback face (the same set owlbar's CI installs).
checkdepends=(otf-geist-mono-nerd noto-fonts ttf-nerd-fonts-symbols-mono)
optdepends=('otf-geist-mono-nerd: the Nerd Font every glyph comes from'
            'noto-fonts: text fallback'
            'ttf-nerd-fonts-symbols-mono: glyphs when the main font has none'
            'mangowm: workspaces, active window and pile through mmsg'
            'niri: workspaces and active window through niri msg'
            'owlnc: the notifications module and toast keep-outs'
            'pipewire-pulse: volume and mic OSD, audio controls (pactl)'
            'wireplumber: audio controls (wpctl)'
            'stasis: the idle plan in the System popout'
            'notmuch: the mail module'
            'khal: the agenda module'
            'todoman: the tasks module (todo)'
            'curl: the weather module (wttr.in) and remote cover art'
            'bluez: the bluetooth module'
            'upower: the battery module'
            'power-profiles-daemon: power profiles in the battery module'
            'gamemode: the gamemode module'
            'tailscale: the tailscale module')
provides=("$_pkgname")
conflicts=("$_pkgname")
# owlkit comes in through Cargo (a git dependency), fetched in prepare().
source=("$_pkgname::git+https://somegit.dev/Owlibou/owlbar.git")
b2sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  # Tags (v0.1.0 and on) give the version; before the first one, fall back to
  # Cargo.toml's version and the commit count.
  if tag=$(git describe --long --tags --abbrev=7 2>/dev/null); then
    echo "$tag" | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -1)" \
      "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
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
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/owlbar "$pkgdir/usr/bin/owlbar"
  install -Dm644 contrib/owlbar.service "$pkgdir/usr/lib/systemd/user/owlbar.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 LICENSES/Apex-MIT.txt "$pkgdir/usr/share/licenses/$pkgname/Apex-MIT.txt"
  # owlkit's built-in themes, compiled in (THEMES.md says which is which).
  for f in Apache-2.0-TokyoNight.txt LGPL-2.1-or-later-Adwaita.txt THEMES.md; do
    install -Dm644 "LICENSES/$f" "$pkgdir/usr/share/licenses/$pkgname/$f"
  done
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
  install -Dm644 docs/DESIGN.md "$pkgdir/usr/share/doc/$_pkgname/DESIGN.md"
}
