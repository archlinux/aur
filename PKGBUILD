# Maintainer: CPT Dawn <ping@cptdawn.dev>
# Tracks the latest commit on main. Derived from packaging/aur/nexus-nm/PKGBUILD.in;
# keep depends, optdepends and the build steps in sync with it.
pkgname=nexus-nm-git
pkgver=2.0.0.r11.g4746809
pkgrel=1
pkgdesc='Keyboard-first TUI and CLI for NetworkManager on Wayland: Wi-Fi, Ethernet, VPN, hotspot and tethering, never as root'
arch=('x86_64' 'aarch64')
url='https://github.com/CPT-Dawn/Nexus'
license=('MIT')
depends=('glibc' 'gcc-libs' 'networkmanager')
makedepends=('cargo' 'git')
optdepends=('polkit: authorise Wi-Fi and Profile changes (see /usr/share/doc/nexus/POLKIT.md)'
            'iw: count the stations joined to a Hotspot'
            'xdg-utils: open a Portal login page in the browser (xdg-open)'
            'xdg-terminal-exec: open a terminal from notification actions (else $TERMINAL is used)')
provides=('nexus' 'nexus-nm')
conflicts=('nexus' 'nexus-nm' 'nexus-nm-bin')
source=("nexus-nm::git+https://github.com/CPT-Dawn/Nexus.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/nexus-nm"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "$srcdir/nexus-nm"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$srcdir/nexus-nm"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p nexus
}

check() {
  cd "$srcdir/nexus-nm"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # The e2e suite needs a private dbus-daemon and optional tools; only the
  # self-contained packaging tests run here.
  cargo test --frozen --release -p nexus --test generate
}

package() {
  cd "$srcdir/nexus-nm"
  packaging/stage.sh target/release/nexus "$pkgdir"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/nexus-nm-git/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/nexus/README.md"
  install -Dm644 docs/polkit.md "$pkgdir/usr/share/doc/nexus/POLKIT.md"
}
