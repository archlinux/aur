# Maintainer: Alexander isoniasid@gmail.com
# SSH client and connection manager: tabs, SFTP, tunnels, serial, Telnet, RDP and VNC in a tab.
# Built from source at the tagged release. The in-app update checker is compiled out:
# pacman delivers updates (the same choice upstream makes for its Flatpak build).

pkgname=myxterm
pkgver=1.0.1
pkgrel=1
pkgdesc="Open-source SSH client and connection manager (MobaXterm alternative)"
arch=('x86_64')
url="https://myxterm.org"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libxkbcommon' 'libxkbcommon-x11' 'libxcb' 'wayland' 'fontconfig' 'hicolor-icon-theme')
makedepends=('git' 'cargo' 'pkgconf')
optdepends=('openssh: ssh-agent and ~/.ssh/config support'
            'alsa-lib: RDP audio playback')
options=('!lto' '!debug')
source=("$pkgname::git+https://github.com/adramelech/MyXterm.git#tag=v$pkgver")
sha256sums=('SKIP')

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=1.100.0
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
  cargo fetch --locked --manifest-path engines/rdp-engine/Cargo.toml \
    --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=1.100.0
  export CARGO_TARGET_DIR=target
  export MYXTERM_VERSION="$pkgver"
  # agents: the MCP server preview, built into upstream's Linux releases; off until enabled in Settings.
  cargo build --frozen --release -p myxterm-desktop --no-default-features --features agents
  cargo build --frozen --release -p myxterm-vnc-engine
  # The RDP engine is its own workspace: crates it uses from the main tree would carry absolute
  # $srcdir paths in panic locations. Remap them to relative ones.
  RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir/$pkgname/=" \
    cargo build --frozen --release --manifest-path engines/rdp-engine/Cargo.toml --target-dir target
}

package() {
  cd "$pkgname"

  install -Dm755 target/release/myxterm             "$pkgdir/usr/bin/myxterm"
  install -Dm755 target/release/myxterm-rdp-engine  "$pkgdir/usr/bin/myxterm-rdp-engine"
  install -Dm755 target/release/myxterm-vnc-engine  "$pkgdir/usr/bin/myxterm-vnc-engine"

  install -Dm644 packaging/linux/org.myxterm.MyXterm.desktop \
    "$pkgdir/usr/share/applications/org.myxterm.MyXterm.desktop"
  install -Dm644 packaging/linux/org.myxterm.MyXterm.metainfo.xml \
    "$pkgdir/usr/share/metainfo/org.myxterm.MyXterm.metainfo.xml"

  for n in 16 32 64 256 512 1024; do
    install -Dm644 "packaging/icon/png/tile-$n.png" \
      "$pkgdir/usr/share/icons/hicolor/${n}x${n}/apps/org.myxterm.MyXterm.png"
  done

  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE NOTICE THIRD_PARTY_LICENSES.md
}
