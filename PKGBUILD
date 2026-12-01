# Maintainer: Matthias Puchstein <matthias at puchstein dot dev>

pkgname=owlock-git
_pkgname=owlock
pkgver=0.3.0.r27.g20fcd1d
pkgrel=1
pkgdesc='Wayland session locker (ext-session-lock-v1) and greetd greeter, with a direct DRM backend (git main)'
arch=(x86_64)
url='https://somegit.dev/Owlibou/owlock'
license=(GPL-3.0-or-later MIT)
# What the binary links, as owlock-bin's recipe in the source tree derives it
# (contrib/aur/owlock-bin/PKGBUILD): libglvnd for libEGL.so.1, which the DRM
# backend loads at run time. No Wayland library: owlock speaks the protocol
# itself.
depends=(glibc libgcc mesa seatd systemd-libs libinput pam libxkbcommon libglvnd)
# owlock and owlkit declare rust-version 1.100, newer than Arch's rust; build
# with rustup's stable toolchain. Python writes the third-party notices.
makedepends=(git rustup python)
# The tests start a private bus, compile keymaps and draw text; one expects
# the theme font to be found.
checkdepends=(dbus xkeyboard-config otf-geist-mono-nerd)
optdepends=('greetd: to run owlock greeter as the login screen'
            'niri: a compositor with ext-session-lock-v1 to lock'
            'mangowm: a compositor with ext-session-lock-v1 to lock'
            'otf-geist-mono-nerd: the theme font, found without configuration'
            'swaylock: a fallback locker, as fallback = ["swaylock", "-f"] in owlock.toml')
provides=("$_pkgname")
conflicts=("$_pkgname")
backup=(etc/pam.d/owlock)
# owlkit comes in through Cargo (a git dependency pinned by tag), fetched in
# prepare().
source=("$_pkgname::git+https://somegit.dev/Owlibou/owlock.git")
b2sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$_pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
  # The licences and notices of the crates the binary links; cargo metadata
  # may fetch, so it runs here and not in build().
  python3 tools/third_party.py -o THIRD-PARTY-NOTICES.txt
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
  cargo test --frozen --release --workspace
}

package() {
  cd "$_pkgname"
  install -Dm755 target/release/owlock "$pkgdir/usr/bin/owlock"
  # The locker as a user unit: `systemctl --user start owlock@NAME` locks.
  install -Dm644 contrib/owlock@.service "$pkgdir/usr/lib/systemd/user/owlock@.service"
  # The PAM service, with its account line.
  install -Dm644 pam.d/owlock "$pkgdir/etc/pam.d/owlock"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 LICENSES/Apex-MIT.txt "$pkgdir/usr/share/licenses/$pkgname/Apex-MIT.txt"
  install -Dm644 THIRD-PARTY-NOTICES.txt "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.txt"
  install -Dm644 -t "$pkgdir/usr/share/doc/$_pkgname" README.md SECURITY.md \
    docs/LOCKER.md docs/GREETER.md docs/DIRECT-GREETER.md
  # No /etc/xdg/owlock/owlock.toml: that file is the administrator's.
}
